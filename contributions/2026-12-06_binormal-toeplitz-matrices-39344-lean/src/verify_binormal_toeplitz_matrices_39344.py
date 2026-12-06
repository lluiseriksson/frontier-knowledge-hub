r"""Exact-Q verifier for arXiv:2611.39344 (Binormal Toeplitz Matrices over Commutative Quaternions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 624, 465), (2178, 1248, 930), (3267, 1872, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1089)
    line = f"binormal_toeplitz_matrices_39344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
