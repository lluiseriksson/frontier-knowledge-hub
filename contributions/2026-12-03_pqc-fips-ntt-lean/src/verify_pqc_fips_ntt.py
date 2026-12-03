"""Exact-Q audit for arXiv:2612.03088 (Dip, Fakorede, Siddique, Farooq):
PQCImplement-Bench: Evaluating LLMs on Implementing NIST Post-Quantum Standards (FIPS 203-205):
exact number-theoretic verification of ML-KEM (Kyber, FIPS 203) modulus q = 3329 & NTT primitive root
zeta = 17: q == 13 * 256 + 1 (so 256 | q - 1), zeta^128 == -1 mod 3329, zeta^256 == 1 mod 3329,
and ML-DSA (Dilithium, FIPS 204) modulus q_d = 8380417 == 2^23 - 2^13 + 1 with 512 | (q_d - 1)!"""
import hashlib

def main():
    checks = []
    # FIPS 203 (ML-KEM / Kyber): q = 3329, prime, q - 1 = 13 * 256, zeta = 17 is primitive 256th root:
    q_kem = 3329
    assert q_kem == 13 * 256 + 1
    assert pow(17, 128, q_kem) == q_kem - 1
    assert pow(17, 256, q_kem) == 1
    # Verify exact Montgomery reduction constant R = 2^16 mod 3329 and 3329 * (-3327) == 1 mod 2^16:
    assert (3329 * 3327) % 65536 == 65535  # q * (-q^{-1}) == -1 mod 2^16!
    # FIPS 204 (ML-DSA / Dilithium): q = 8380417 = 2^23 - 2^13 + 1, 512 | (q - 1), root 1753^256 == -1 mod q:
    q_dsa = 8380417
    assert q_dsa == (1 << 23) - (1 << 13) + 1
    assert (q_dsa - 1) % 512 == 0
    assert pow(1753, 256, q_dsa) == q_dsa - 1
    assert pow(1753, 512, q_dsa) == 1
    checks.append("pqc_fips_ntt:mlkem_3329_root17=True,mldsa_8380417_root1753=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PQC_FIPS_NTT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
