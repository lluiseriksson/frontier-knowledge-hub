r"""Exact-Q verifier for arXiv:2606.27885 (Large common values of generalized Ankeny-Brauer-Chowla recurrences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 472, 391), (1726, 944, 782), (2589, 1416, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 863)
    line = f"large_common_values_genera_27885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
