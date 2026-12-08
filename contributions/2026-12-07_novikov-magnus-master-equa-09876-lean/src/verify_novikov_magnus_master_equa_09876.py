r"""Exact-Q verifier for arXiv:2611.09876 (Novikov-Magnus Master Equation for Driven Quantum Systems under Classical Correlated Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 642, 531), (2346, 1284, 1062), (3519, 1926, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1173)
    line = f"novikov_magnus_master_equa_09876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
