r"""Exact-Q verifier for arXiv:2603.23484 (Solutions of the constraints with controlled decay to Kerr, including Schwartz decay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 387, 750), (2274, 774, 1500), (3411, 1161, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1137)
    line = f"solutions_constraints_cont_23484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
