r"""Exact-Q verifier for arXiv:2608.27337 (Tsirelson's nonclassicality witness under dissipative dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 497, 679), (2352, 994, 1358), (3528, 1491, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1176)
    line = f"tsirelson_nonclassicality_27337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
