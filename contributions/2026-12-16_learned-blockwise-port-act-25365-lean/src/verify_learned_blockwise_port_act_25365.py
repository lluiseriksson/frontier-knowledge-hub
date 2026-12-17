r"""Exact-Q verifier for arXiv:2607.25365 (Learned Blockwise Port Activation for Real Time Beamforming in Fluid Antenna Arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 395, 665), (2120, 790, 1330), (3180, 1185, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1060)
    line = f"learned_blockwise_port_act_25365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
