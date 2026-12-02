/**
 * OBB Corridor — Zero-Cost Edge Lead Guillotine (`cloudflare_guillotine_worker.js`)
 * License: GNU AGPLv3 | Attestation: probabilistic_structural
 *
 * Node 0 Credential Hygiene: ZERO hardcoded SIDs, tokens, or phone numbers.
 * Configure secrets exclusively via `wrangler secret put`:
 *   - env.ALLOWED_ORIGIN
 *   - env.WEBHOOK_SHARED_SECRET
 *   - env.DISPATCH_WEBHOOK_URL (routes to local OBB Hub / WhatsApp Business / SMS gateway)
 *   - env.LEAD_DEDUP_KV (Cloudflare KV namespace binding for 24h anti-spam deduplication)
 */

const PRIME_MOD = 2147483647n;

async function sha256Hex(text) {
  const bytes = new TextEncoder().encode(text);
  const digest = await crypto.subtle.digest("SHA-256", bytes);
  return [...new Uint8Array(digest)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

async function deriveVec(seed, dim) {
  const out = [];
  for (let i = 0; i < dim; i++) {
    const hex = await sha256Hex(`${seed}:${i}`);
    const head = BigInt("0x" + hex.slice(0, 8));
    out.push(head % PRIME_MOD);
  }
  return out;
}

export default {
  async fetch(request, env) {
    const origin = env.ALLOWED_ORIGIN || "https://corridor.sweetbrier.si";
    const corsHeaders = {
      "Access-Control-Allow-Origin": origin,
      "Access-Control-Allow-Methods": "POST, OPTIONS",
      "Access-Control-Allow-Headers": "Content-Type",
      "Content-Security-Policy": "default-src 'none'; frame-ancestors 'none'",
      "X-Content-Type-Options": "nosniff",
    };

    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers: corsHeaders });
    }
    if (request.method !== "POST") {
      return new Response(JSON.stringify({ error: "Method not allowed" }), {
        status: 405,
        headers: { ...corsHeaders, "Content-Type": "application/json" },
      });
    }

    const rawBody = await request.text();
    if (rawBody.length > 4096) {
      return new Response(JSON.stringify({ error: "Payload exceeds 4KB safety ceiling" }), {
        status: 413,
        headers: { ...corsHeaders, "Content-Type": "application/json" },
      });
    }

    let payload;
    try {
      payload = JSON.parse(rawBody);
    } catch {
      return new Response(JSON.stringify({ error: "Malformed JSON" }), {
        status: 400,
        headers: { ...corsHeaders, "Content-Type": "application/json" },
      });
    }

    const { seed, nonce, dimension = 24, modulus_target = 97, quote } = payload;
    if (typeof seed !== "string" || typeof nonce !== "number" || nonce < 0 || nonce >= 8192 || !quote) {
      return new Response(JSON.stringify({ error: "Missing PoW or quote envelope" }), {
        status: 400,
        headers: { ...corsHeaders, "Content-Type": "application/json" },
      });
    }

    // 1. Verify sovereign algebraic Proof-of-Work (zero US CAPTCHA dependency)
    const uVec = await deriveVec(seed, dimension);
    const vVec = await deriveVec(`${seed}:nonce:${nonce}`, dimension);
    let dot = 0n;
    for (let i = 0; i < dimension; i++) {
      dot = (dot + ((uVec[i] * vVec[i]) % PRIME_MOD)) % PRIME_MOD;
    }
    if (dot % BigInt(modulus_target) !== 0n) {
      return new Response(JSON.stringify({ error: "Algebraic PoW verification failed" }), {
        status: 403,
        headers: { ...corsHeaders, "Content-Type": "application/json" },
      });
    }

    // 2. Deduplicate via Cloudflare KV if bound
    const dedupKey = `pow:${await sha256Hex(`${seed}:${JSON.stringify(quote)}`)}`;
    if (env.LEAD_DEDUP_KV) {
      const existing = await env.LEAD_DEDUP_KV.get(dedupKey);
      if (existing) {
        return new Response(JSON.stringify({ status: "deduplicated" }), {
          status: 200,
          headers: { ...corsHeaders, "Content-Type": "application/json" },
        });
      }
      await env.LEAD_DEDUP_KV.put(dedupKey, "1", { expirationTtl: 86400 });
    }

    // 3. Forward verified quote to local Kombo Co-op Switchboard
    if (env.DISPATCH_WEBHOOK_URL) {
      await fetch(env.DISPATCH_WEBHOOK_URL, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-OBB-Attestation": "probabilistic_structural",
          "Authorization": `Bearer ${env.WEBHOOK_SHARED_SECRET || ""}`,
        },
        body: JSON.stringify({ dedupKey, verified_pow: true, quote }),
      });
    }

    return new Response(
      JSON.stringify({ status: "routed_direct_zero_commission", receipt_key: dedupKey }),
      { status: 200, headers: { ...corsHeaders, "Content-Type": "application/json" } }
    );
  },
};
