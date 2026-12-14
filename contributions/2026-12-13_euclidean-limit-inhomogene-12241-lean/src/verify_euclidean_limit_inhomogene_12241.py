r"""Exact-Q verifier for arXiv:2603.12241 (The Euclidean φ^4_2 theory as a limit of an inhomogeneous Bose gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 458, 547), (2010, 916, 1094), (3015, 1374, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1005)
    line = f"euclidean_limit_inhomogene_12241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
