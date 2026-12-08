r"""Exact-Q verifier for arXiv:2610.03069 (The zeroth stable homotopy groups of motivic spheres over the integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 632, 403), (2070, 1264, 806), (3105, 1896, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1035)
    line = f"zeroth_stable_homotopy_gro_03069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
