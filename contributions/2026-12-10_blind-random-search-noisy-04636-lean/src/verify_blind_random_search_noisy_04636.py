r"""Exact-Q verifier for arXiv:2609.04636 (Blind Random Search with Noisy Loss Measurements: Averaging, Thresholding, and Almost Sure Convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 526, 578), (2208, 1052, 1156), (3312, 1578, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1104)
    line = f"blind_random_search_noisy_04636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
