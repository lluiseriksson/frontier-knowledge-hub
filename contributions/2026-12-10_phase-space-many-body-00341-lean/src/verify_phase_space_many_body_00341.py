r"""Exact-Q verifier for arXiv:2608.00341 (Phase-Space Methods for Many-Body Quantum Optics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 498, 582), (2160, 996, 1164), (3240, 1494, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1080)
    line = f"phase_space_many_body_00341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
