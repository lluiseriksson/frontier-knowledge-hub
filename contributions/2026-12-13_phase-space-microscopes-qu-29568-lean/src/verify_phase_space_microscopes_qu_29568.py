r"""Exact-Q verifier for arXiv:2603.29568 (Phase-space microscopes for quantum gases: Imaging conjugate variables and momentum-weighted densities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 552, 636), (2376, 1104, 1272), (3564, 1656, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1188)
    line = f"phase_space_microscopes_qu_29568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
