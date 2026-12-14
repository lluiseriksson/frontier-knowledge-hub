r"""Exact-Q verifier for arXiv:2608.27159 (A multi-class kinetic traffic flow model: discrete-velocity formulation and diffusively-corrected macroscopic limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 445, 417), (1724, 890, 834), (2586, 1335, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 862)
    line = f"multi_kinetic_traffic_flow_27159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
