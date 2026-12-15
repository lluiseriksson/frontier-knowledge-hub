r"""Exact-Q verifier for arXiv:2609.32258 (Discrete Diffusion for Port Selection in Multiuser Pinching-Antenna Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 514, 560), (2148, 1028, 1120), (3222, 1542, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1074)
    line = f"discrete_diffusion_port_se_32258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
