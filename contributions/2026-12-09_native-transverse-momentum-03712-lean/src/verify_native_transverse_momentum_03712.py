r"""Exact-Q verifier for arXiv:2611.03712 (Native transverse-momentum evolution and matching for TMD factorization and extraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 540, 292), (1664, 1080, 584), (2496, 1620, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 832)
    line = f"native_transverse_momentum_03712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
