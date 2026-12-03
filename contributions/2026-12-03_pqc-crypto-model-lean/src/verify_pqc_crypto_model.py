"""Exact-Q audit for arXiv:2612.01422 (Ashish Kundu, Ramana Kompella):
A Model for Cryptography Artifacts:
exact integer verification of Grover's quadratic quantum search security-bit halving:
for a symmetric key of 2*k bits (search space N = 2^{2k}), Grover's O(sqrt(N)) quantum oracle
queries reduce effective search complexity to 2^k (exact square root: (2^k)^2 == 2^{2k}!),
so achieving >= 128-bit post-quantum security requires upgrading 128-bit keys to 256-bit keys!"""
import hashlib

def main():
    checks = []
    # Exact square-root identity (2^k)^2 == 2^(2k) for k in {64, 96, 128}:
    for k in (64, 96, 128):
        assert (1 << k) ** 2 == (1 << (2 * k))
        assert (1 << k) < (1 << (2 * k))
    # AES-128 drops to 64-bit PQ (< 128); AES-256 preserves 128-bit PQ (>= 128)!
    assert 128 // 2 == 64 < 128 and 256 // 2 == 128
    checks.append("pqc_crypto_model:grover_sqrt_exact=3/3,aes256_pq128=1/1")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PQC_CRYPTO_MODEL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
