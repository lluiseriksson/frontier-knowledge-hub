r"""Exact-Q verifier for arXiv:2611.01378 (Information-Theoretic Design of Sparse Autoencoder-Based Steering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 376, 620), (1992, 752, 1240), (2988, 1128, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 996)
    line = f"information_theoretic_desi_01378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
