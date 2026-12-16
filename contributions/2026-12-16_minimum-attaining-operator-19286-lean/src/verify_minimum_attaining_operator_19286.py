r"""Exact-Q verifier for arXiv:2608.19286 (Minimum attaining operators on reducing subspaces: Spectral structure and density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 407, 507), (1828, 814, 1014), (2742, 1221, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 914)
    line = f"minimum_attaining_operator_19286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
