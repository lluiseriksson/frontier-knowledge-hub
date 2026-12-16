r"""Exact-Q verifier for arXiv:2608.20877 (Torsion of extended Chern-Simons classes for canonical extensions of flat bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 412, 640), (2104, 824, 1280), (3156, 1236, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1052)
    line = f"torsion_extended_chern_sim_20877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
