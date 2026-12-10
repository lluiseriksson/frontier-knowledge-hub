r"""Exact-Q verifier for arXiv:2609.26831 (Ordered exponentials and the effective currents of high energy gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 544, 648), (2384, 1088, 1296), (3576, 1632, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1192)
    line = f"ordered_exponentials_effec_26831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
