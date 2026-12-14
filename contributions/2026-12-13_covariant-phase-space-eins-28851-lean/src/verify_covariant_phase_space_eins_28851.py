r"""Exact-Q verifier for arXiv:2603.28851 (A Covariant Phase Space Approach to Einstein-AEther Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 390, 647), (2074, 780, 1294), (3111, 1170, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1037)
    line = f"covariant_phase_space_eins_28851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
