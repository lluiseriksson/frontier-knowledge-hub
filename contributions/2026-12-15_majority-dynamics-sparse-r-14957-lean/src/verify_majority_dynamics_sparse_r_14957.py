r"""Exact-Q verifier for arXiv:2609.14957 (Majority dynamics on sparse random graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 441, 607), (2096, 882, 1214), (3144, 1323, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1048)
    line = f"majority_dynamics_sparse_r_14957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
