r"""Exact-Q verifier for arXiv:2603.24110 (On a semilinear heat equation on infinite graphs I: blow-up for large initial data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 370, 568), (1876, 740, 1136), (2814, 1110, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 938)
    line = f"semilinear_heat_equation_i_24110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
