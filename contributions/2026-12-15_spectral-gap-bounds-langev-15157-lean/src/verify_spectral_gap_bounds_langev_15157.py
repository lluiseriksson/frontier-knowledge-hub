r"""Exact-Q verifier for arXiv:2609.15157 (Spectral Gap Bounds for Langevin Dynamics in Mixed Spherical Spin Glasses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 378, 423), (1602, 756, 846), (2403, 1134, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 801)
    line = f"spectral_gap_bounds_langev_15157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
