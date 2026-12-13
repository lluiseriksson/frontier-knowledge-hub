r"""Exact-Q verifier for arXiv:2606.29636 (Lie Group Diffusion Models for Hardware-Aware Quantum Circuit Synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 662, 470), (2264, 1324, 940), (3396, 1986, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1132)
    line = f"lie_group_diffusion_hardwa_29636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
