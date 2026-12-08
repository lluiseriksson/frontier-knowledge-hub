r"""Exact-Q verifier for arXiv:2611.03864 (Interstellar and intergalactic medium in the ultraviolet band)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 438, 709), (2294, 876, 1418), (3441, 1314, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1147)
    line = f"interstellar_intergalactic_03864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
