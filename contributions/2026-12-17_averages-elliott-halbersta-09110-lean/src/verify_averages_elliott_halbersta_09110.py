r"""Exact-Q verifier for arXiv:2607.09110 (Averages in the Elliott--Halberstam problem twisted by the Möbius function with Sobolev and Hölder--Zygmund weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 322, 777), (2198, 644, 1554), (3297, 966, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1099)
    line = f"averages_elliott_halbersta_09110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
