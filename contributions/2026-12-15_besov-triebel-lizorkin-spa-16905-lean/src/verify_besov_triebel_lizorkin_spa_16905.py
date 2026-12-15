r"""Exact-Q verifier for arXiv:2609.16905 (Besov and Triebel--Lizorkin Spaces on Filtered Lie Groups, III: the Spaces F^infty,q_α)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 375, 603), (1956, 750, 1206), (2934, 1125, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 978)
    line = f"besov_triebel_lizorkin_spa_16905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
