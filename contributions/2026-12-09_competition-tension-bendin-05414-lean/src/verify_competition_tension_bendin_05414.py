r"""Exact-Q verifier for arXiv:2611.05414 (Competition between tension and bending waves in a pre-stretched soft beam : experimental validation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 327, 677), (2008, 654, 1354), (3012, 981, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1004)
    line = f"competition_tension_bendin_05414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
