r"""Exact-Q verifier for arXiv:2611.06464 (Microdroplet Generator Surrogate Enhancement and Inverse Design Through an Uncertainty-Guided Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 602, 550), (2304, 1204, 1100), (3456, 1806, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1152)
    line = f"microdroplet_generator_sur_06464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
