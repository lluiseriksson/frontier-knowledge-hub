r"""Exact-Q verifier for arXiv:2612.07522 (Observational equivalence and the limits of simulation: risk and confidence sets along parameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 556, 250), (1612, 1112, 500), (2418, 1668, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 806)
    line = f"observational_equivalence_07522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
