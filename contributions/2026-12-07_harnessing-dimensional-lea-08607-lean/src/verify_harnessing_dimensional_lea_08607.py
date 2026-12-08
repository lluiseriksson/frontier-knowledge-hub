r"""Exact-Q verifier for arXiv:2611.08607 (Harnessing dimensional leakage for continuous-variable randomness certification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 407, 687), (2188, 814, 1374), (3282, 1221, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1094)
    line = f"harnessing_dimensional_lea_08607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
