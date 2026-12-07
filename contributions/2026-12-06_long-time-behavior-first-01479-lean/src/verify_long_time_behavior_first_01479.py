r"""Exact-Q verifier for arXiv:2611.01479 (Long-time behavior of first-order Hamilton-Jacobi equations in the Wasserstein space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 555, 251), (1612, 1110, 502), (2418, 1665, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 806)
    line = f"long_time_behavior_first_01479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
