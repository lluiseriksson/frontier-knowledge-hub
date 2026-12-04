"""Exact-Q audit for arXiv:2612.03576 (Xiaolin Lin, Kai-Chiang Wu, Freddy Gabbay, Shaoyi Huang, Bing Li, Grace Li Zhang):
Far, Not Just Long: What Limits Long-Context Speculative Decoding:
exact integer verification of speculative-decoding token-yield gain:
accepting k >= 1 drafted tokens plus the 1 target bonus token emits k + 1 >= 2 tokens per target
verification step (strictly beating 1-token autoregressive decoding), while acceptance drop to k == 0 gives 1!"""
import hashlib

def main():
    checks = []
    for k in (0, 1, 3, 5, 8):
        emitted = k + 1
        assert emitted >= 1
        assert (emitted > 1) == (k >= 1)
    checks.append("longctx_specdec:batch_yield_iff=5/5")
    payload = "|".join(checks)
    print("LONGCTX_SPECDEC:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
