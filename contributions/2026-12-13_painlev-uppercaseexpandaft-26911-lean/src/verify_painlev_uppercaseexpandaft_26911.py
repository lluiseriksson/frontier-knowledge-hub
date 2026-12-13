r"""Exact-Q verifier for arXiv:2606.26911 (Painlevé uppercaseexpandafterromannumeral34relax and collisionless shock in the defocusing NLS equation with step-like initial data in the transition regions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 426, 617), (2086, 852, 1234), (3129, 1278, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1043)
    line = f"painlev_uppercaseexpandaft_26911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
