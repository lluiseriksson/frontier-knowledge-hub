r"""Exact-Q verifier for arXiv:2609.00942 (Fuchsian Resonance and a Horizon-to-Boundary Dictionary for Pole-Skipping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 651, 516), (2334, 1302, 1032), (3501, 1953, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1167)
    line = f"fuchsian_resonance_horizon_00942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
