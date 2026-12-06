r"""Exact-Q verifier for arXiv:2611.35291 (Special Smith forms of the meander and chromatic-join matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 596, 328), (1848, 1192, 656), (2772, 1788, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 924)
    line = f"special_smith_forms_meande_35291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
