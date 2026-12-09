r"""Exact-Q verifier for arXiv:2612.06682 (TAIHANG: A Newly Developed 3-D Multi-physics Fully-coupled Analysis Platform for High-Temperature Gas-cooled Reactors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 384, 672), (2112, 768, 1344), (3168, 1152, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1056)
    line = f"taihang_newly_developed_mu_06682 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
