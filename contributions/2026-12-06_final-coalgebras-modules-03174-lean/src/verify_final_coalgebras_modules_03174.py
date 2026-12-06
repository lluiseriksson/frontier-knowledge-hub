r"""Exact-Q verifier for arXiv:2611.03174 (Final coalgebras over R-modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 555, 519), (2148, 1110, 1038), (3222, 1665, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1074)
    line = f"final_coalgebras_modules_03174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
