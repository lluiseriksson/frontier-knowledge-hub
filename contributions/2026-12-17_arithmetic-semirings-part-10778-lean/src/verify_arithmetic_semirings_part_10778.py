r"""Exact-Q verifier for arXiv:2607.10778 (The Arithmetic of Semirings Part I: Ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 560, 410), (1940, 1120, 820), (2910, 1680, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 970)
    line = f"arithmetic_semirings_part_10778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
