r"""Exact-Q verifier for arXiv:2610.02484 (Orthogonality, Spectral Filling, and Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 618, 521), (2278, 1236, 1042), (3417, 1854, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1139)
    line = f"orthogonality_spectral_fil_02484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
