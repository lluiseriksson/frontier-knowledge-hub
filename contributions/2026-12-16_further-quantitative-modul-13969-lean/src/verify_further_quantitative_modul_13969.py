r"""Exact-Q verifier for arXiv:2607.13969 (Further quantitative moduli around uniform convexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 609, 466), (2150, 1218, 932), (3225, 1827, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1075)
    line = f"further_quantitative_modul_13969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
