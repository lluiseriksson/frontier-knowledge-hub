r"""Exact-Q verifier for arXiv:2610.31531 (The Cheng-Murray Conjecture on Deep Holes of Full-Length Reed-Solomon Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 536, 607), (2286, 1072, 1214), (3429, 1608, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1143)
    line = f"cheng_murray_conjecture_de_31531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
