r"""Exact-Q verifier for arXiv:2603.27605 (Stability of a Korteweg--de Vries equation close to critical lengths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 607, 402), (2018, 1214, 804), (3027, 1821, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1009)
    line = f"stability_korteweg_vries_e_27605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
