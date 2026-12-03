"""Exact-Q audit for arXiv:2612.01165 (Yu-Chieh Chao, Weyl Lu, Yubei Chen, Zhi Ding):
Approaching the Bit Limit: Lossless Latent Compression with Rate-Verifiable Environments:
exact rational verification of Kraft-McMillan prefix-code inequality sum 2^{-l_i} <= 1 and
redundancy gap R - H_sem >= 0 on an exact dyadic semantic source."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact dyadic semantic source p = (1/2, 1/4, 1/8, 1/8) -> exact Shannon entropy H = 1/2*1 + 1/4*2 + 2*(1/8*3) = 7/4 bits!
    probs = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(1, 8)]
    opt_lens = [1, 2, 3, 3]
    sub_lens = [2, 2, 2, 2]  # Uniform 2-bit code: rate R = 2 > 7/4 = H_sem!
    assert sum(probs) == 1
    assert sum(Fraction(1, 2**l) for l in opt_lens) == 1
    assert sum(Fraction(1, 2**l) for l in sub_lens) == 1
    H_sem = sum(p * l for p, l in zip(probs, opt_lens))
    R_sub = sum(p * l for p, l in zip(probs, sub_lens))
    assert H_sem == Fraction(7, 4) and R_sub == Fraction(2) and R_sub - H_sem == Fraction(1, 4) > 0
    checks.append(f"rate_verifiable_pllc:H_sem={H_sem},R_sub={R_sub},gap={R_sub-H_sem}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RATE_VERIFIABLE_PLLC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
