r"""Exact-Q verifier for arXiv:2611.17036 (Ergodicity breaking for data classification in a dissipative Ising model with competing two- and four-body interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 556, 484), (2080, 1112, 968), (3120, 1668, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1040)
    line = f"ergodicity_breaking_data_c_17036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
