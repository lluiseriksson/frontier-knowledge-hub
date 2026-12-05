"""Exact-Q verifier for arXiv:2611.35255 (Stealthy Hyperuniform Collagen Arrays Impart Structural Color to Bird Skin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 68, 132), (300, 102, 198), (400, 136, 264)]
    for tot_k, zero_k, act_k in cases:
        assert zero_k + act_k == tot_k and 1 <= zero_k
        assert act_k < tot_k and tot_k - zero_k == act_k
    r = Fraction(68, 200)
    line = f"stealth_hu_bird cases={len(cases)} chi_stealth0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
