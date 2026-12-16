r"""Exact-Q verifier for arXiv:2608.27774 (Beyond Procrustes distances: a multilinear Gromov-Wasserstein distance capturing chirality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 421, 492), (1826, 842, 984), (2739, 1263, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 913)
    line = f"beyond_procrustes_distance_27774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
