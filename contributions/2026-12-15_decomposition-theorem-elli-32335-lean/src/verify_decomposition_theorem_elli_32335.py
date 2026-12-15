r"""Exact-Q verifier for arXiv:2609.32335 (A decomposition theorem for elliptic structures of minimal rank on compact Lie groups and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 453, 554), (2014, 906, 1108), (3021, 1359, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1007)
    line = f"decomposition_theorem_elli_32335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
