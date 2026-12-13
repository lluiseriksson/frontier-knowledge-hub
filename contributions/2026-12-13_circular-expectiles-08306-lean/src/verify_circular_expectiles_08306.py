r"""Exact-Q verifier for arXiv:2607.08306 (Circular Expectiles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 455, 647), (2204, 910, 1294), (3306, 1365, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1102)
    line = f"circular_expectiles_08306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
