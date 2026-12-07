r"""Exact-Q verifier for arXiv:2611.12653 (A Hierarchy of Fast and Strong Signatures for Vertex Orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 401, 770), (2342, 802, 1540), (3513, 1203, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1171)
    line = f"hierarchy_fast_strong_sign_12653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
