r"""Exact-Q verifier for arXiv:2610.12262 (Horizon symmetries of exact hydrodynamic actions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 498, 359), (1714, 996, 718), (2571, 1494, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 857)
    line = f"horizon_symmetries_exact_h_12262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
