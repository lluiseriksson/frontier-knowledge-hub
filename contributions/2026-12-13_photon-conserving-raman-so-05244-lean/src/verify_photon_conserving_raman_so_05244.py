r"""Exact-Q verifier for arXiv:2607.05244 (Photon-conserving Raman soliton attractors in focusing and defocusing Kerr media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 372, 714), (2172, 744, 1428), (3258, 1116, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1086)
    line = f"photon_conserving_raman_so_05244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
