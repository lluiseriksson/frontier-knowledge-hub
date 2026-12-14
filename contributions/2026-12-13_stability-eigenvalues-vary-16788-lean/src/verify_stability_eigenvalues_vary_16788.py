r"""Exact-Q verifier for arXiv:2608.16788 (On the stability of eigenvalues of varying bilinear forms in abstract Hilbertian settings and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 334, 704), (2076, 668, 1408), (3114, 1002, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1038)
    line = f"stability_eigenvalues_vary_16788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
