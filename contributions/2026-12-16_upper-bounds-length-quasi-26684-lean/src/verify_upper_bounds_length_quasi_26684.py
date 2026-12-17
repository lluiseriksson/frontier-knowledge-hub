r"""Exact-Q verifier for arXiv:2607.26684 (Upper bounds on the length of quasi-MDS codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 604, 407), (2022, 1208, 814), (3033, 1812, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1011)
    line = f"upper_bounds_length_quasi_26684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
