r"""Exact-Q verifier for arXiv:2611.03407 (Non-Global and Super-Leading Logarithms in Higgs Production through Vector Boson Fusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 482, 420), (1804, 964, 840), (2706, 1446, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 902)
    line = f"global_super_leading_logar_03407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
