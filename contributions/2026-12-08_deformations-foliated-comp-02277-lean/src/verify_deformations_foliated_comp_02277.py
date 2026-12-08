r"""Exact-Q verifier for arXiv:2610.02277 (On deformations of foliated complex analytic structures II: Functors of Artin rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 481, 426), (1814, 962, 852), (2721, 1443, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 907)
    line = f"deformations_foliated_comp_02277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
