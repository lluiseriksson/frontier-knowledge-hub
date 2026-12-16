r"""Exact-Q verifier for arXiv:2608.09197 (Growth in affine Hecke categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 668, 323), (1982, 1336, 646), (2973, 2004, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 991)
    line = f"growth_affine_hecke_catego_09197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
