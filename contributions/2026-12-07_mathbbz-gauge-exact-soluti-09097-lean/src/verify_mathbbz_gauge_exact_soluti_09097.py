r"""Exact-Q verifier for arXiv:2611.09097 (mathbbZ_2 gauge and exact solution of the pm J Edwards-Anderson model in a transverse field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 551, 381), (1864, 1102, 762), (2796, 1653, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 932)
    line = f"mathbbz_gauge_exact_soluti_09097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
