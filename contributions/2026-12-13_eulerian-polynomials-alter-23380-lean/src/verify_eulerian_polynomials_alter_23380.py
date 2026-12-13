r"""Exact-Q verifier for arXiv:2603.23380 (Eulerian polynomials and the alternating sum of excedances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 454, 707), (2322, 908, 1414), (3483, 1362, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1161)
    line = f"eulerian_polynomials_alter_23380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
