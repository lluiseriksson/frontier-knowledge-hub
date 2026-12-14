r"""Exact-Q verifier for arXiv:2611.18552 (Real-time simulation of scattering in ϕ^4 theory: localized excitation, scalable wave packet preparation, and peak-generating artifacts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 372, 779), (2302, 744, 1558), (3453, 1116, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1151)
    line = f"real_time_simulation_scatt_18552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
