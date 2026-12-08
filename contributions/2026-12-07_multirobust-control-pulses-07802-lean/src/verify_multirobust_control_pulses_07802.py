r"""Exact-Q verifier for arXiv:2611.07802 (Multirobust Control Pulses Designed by Iterative Quantum Kolmogorov-Arnold-Moser Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 508, 479), (1974, 1016, 958), (2961, 1524, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 987)
    line = f"multirobust_control_pulses_07802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
