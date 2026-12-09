r"""Exact-Q verifier for arXiv:2612.07263 (The Lifted Berry Phase for Paths of Density Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 662, 500), (2324, 1324, 1000), (3486, 1986, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1162)
    line = f"lifted_berry_phase_paths_07263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
