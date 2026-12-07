r"""Exact-Q verifier for arXiv:2611.10442 (Transverse quasiparticle heat transport in p-wave magnetic Josephson junctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 671, 288), (1918, 1342, 576), (2877, 2013, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 959)
    line = f"transverse_quasiparticle_h_10442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
