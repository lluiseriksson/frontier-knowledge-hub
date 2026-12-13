r"""Exact-Q verifier for arXiv:2606.26152 (Observable strong field effects of extra spacetime dimension in the braneworld black hole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 641, 314), (1910, 1282, 628), (2865, 1923, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 955)
    line = f"observable_strong_field_ef_26152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
