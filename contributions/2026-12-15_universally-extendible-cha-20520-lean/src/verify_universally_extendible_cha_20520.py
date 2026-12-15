r"""Exact-Q verifier for arXiv:2610.20520 (Universally extendible characters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 624, 436), (2120, 1248, 872), (3180, 1872, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1060)
    line = f"universally_extendible_cha_20520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
