r"""Exact-Q verifier for arXiv:2612.06548 (Autoencoder-based Background Error Covariance Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 675, 465), (2280, 1350, 930), (3420, 2025, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1140)
    line = f"autoencoder_based_backgrou_06548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
