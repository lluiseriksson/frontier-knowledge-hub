"""Exact-Q verifier for arXiv:2612.03651 (AutoCache LLM shared-prefix KV-cache prefill token savings)."""
import hashlib

def main():
    prefix_tok, requests = 4096, 16
    no_cache = prefix_tok * requests
    cached = prefix_tok
    assert no_cache - cached == prefix_tok * (requests - 1) == 61440
    line = f"prefix={prefix_tok} reqs={requests} saved_prefill_tok={no_cache - cached}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
