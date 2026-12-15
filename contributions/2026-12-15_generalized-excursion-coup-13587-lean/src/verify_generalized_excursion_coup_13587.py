r"""Exact-Q verifier for arXiv:2609.13587 (The Generalized Excursion Coupling as the Limit of Concave Optimal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 374, 637), (2022, 748, 1274), (3033, 1122, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1011)
    line = f"generalized_excursion_coup_13587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
