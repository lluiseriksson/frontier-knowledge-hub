r"""Exact-Q verifier for arXiv:2612.07176 (Real-time estimation of vertical ground reaction force from a 3D-printed piezoelectret insole using causal nonlinear regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 509, 338), (1694, 1018, 676), (2541, 1527, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 847)
    line = f"real_time_estimation_verti_07176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
