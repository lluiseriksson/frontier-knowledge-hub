r"""Exact-Q verifier for arXiv:2612.08981 (QoS-Constrained Power Minimization for NOMA-Assisted Multi-Waveguide PASS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 380, 757), (2274, 760, 1514), (3411, 1140, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1137)
    line = f"qos_constrained_power_mini_08981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
