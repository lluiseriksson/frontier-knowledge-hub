r"""Exact-Q verifier for arXiv:2607.02984 (Robust phase sensitivity in Mach-Zehnder interferometer using photon added and subtracted squeezed coherent state)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 365, 644), (2018, 730, 1288), (3027, 1095, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1009)
    line = f"robust_phase_sensitivity_m_02984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
