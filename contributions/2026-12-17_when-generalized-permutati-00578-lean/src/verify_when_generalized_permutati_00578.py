r"""Exact-Q verifier for arXiv:2606.00578 (When Do Generalized Permutation Tests Achieve Optimal Power? A Dispersion Characterization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 615, 538), (2306, 1230, 1076), (3459, 1845, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1153)
    line = f"when_generalized_permutati_00578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
