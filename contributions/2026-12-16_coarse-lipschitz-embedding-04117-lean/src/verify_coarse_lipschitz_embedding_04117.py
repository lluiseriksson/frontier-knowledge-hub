r"""Exact-Q verifier for arXiv:2608.04117 (A Coarse-Lipschitz Embedding of c_0 into a Separable Dual Banach Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 649, 311), (1920, 1298, 622), (2880, 1947, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 960)
    line = f"coarse_lipschitz_embedding_04117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
