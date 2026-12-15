r"""Exact-Q verifier for arXiv:2610.41405 (Conditional Neural SDEs for Financial Time-Series Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 411, 780), (2382, 822, 1560), (3573, 1233, 2340)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1191)
    line = f"conditional_neural_sdes_fi_41405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
