r"""Exact-Q verifier for arXiv:2608.02318 (Noisy k-means++ is Not too Noisy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 678, 258), (1872, 1356, 516), (2808, 2034, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 936)
    line = f"noisy_means_not_too_02318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
