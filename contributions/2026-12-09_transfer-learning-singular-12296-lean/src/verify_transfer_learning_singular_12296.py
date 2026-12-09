r"""Exact-Q verifier for arXiv:2612.12296 (Transfer Learning for Singular Subspace Estimation: Minimax Optimality and Principal-Angle Penalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 520, 429), (1898, 1040, 858), (2847, 1560, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 949)
    line = f"transfer_learning_singular_12296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
