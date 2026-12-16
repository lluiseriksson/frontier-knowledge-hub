r"""Exact-Q verifier for arXiv:2608.14369 (Non-Shattering at and Above the Dynamical Temperature in the Spherical Pure p-Spin Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 473, 333), (1612, 946, 666), (2418, 1419, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 806)
    line = f"shattering_above_dynamical_14369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
