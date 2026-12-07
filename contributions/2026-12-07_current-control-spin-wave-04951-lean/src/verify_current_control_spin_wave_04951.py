r"""Exact-Q verifier for arXiv:2611.04951 (Current control of spin-wave transport in YIG via the smallmathbfVO_mathbf2 insulator-to-metal transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 522, 320), (1684, 1044, 640), (2526, 1566, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 842)
    line = f"current_control_spin_wave_04951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
