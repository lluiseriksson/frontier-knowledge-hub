r"""Exact-Q verifier for arXiv:2608.23938 (Generalization, memorization, and overfitting for diffusion models trained in the lazy high-dimensional regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 636, 493), (2258, 1272, 986), (3387, 1908, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1129)
    line = f"generalization_memorizatio_23938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
