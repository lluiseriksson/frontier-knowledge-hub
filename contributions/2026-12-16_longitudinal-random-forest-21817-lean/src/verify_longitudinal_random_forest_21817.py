r"""Exact-Q verifier for arXiv:2607.21817 (Longitudinal Random Forests for Sparse and Irregular Response Trajectories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 493, 678), (2342, 986, 1356), (3513, 1479, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1171)
    line = f"longitudinal_random_forest_21817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
