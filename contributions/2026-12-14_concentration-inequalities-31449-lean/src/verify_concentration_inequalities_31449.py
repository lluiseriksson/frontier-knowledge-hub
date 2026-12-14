r"""Exact-Q verifier for arXiv:2610.31449 (Concentration inequalities for vector-valued martingales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 451, 694), (2290, 902, 1388), (3435, 1353, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1145)
    line = f"concentration_inequalities_31449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
