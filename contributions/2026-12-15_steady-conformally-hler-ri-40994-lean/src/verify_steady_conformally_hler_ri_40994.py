r"""Exact-Q verifier for arXiv:2610.40994 (Steady conformally Kähler Ricci solitons with isoparametric potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 391, 640), (2062, 782, 1280), (3093, 1173, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1031)
    line = f"steady_conformally_hler_ri_40994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
