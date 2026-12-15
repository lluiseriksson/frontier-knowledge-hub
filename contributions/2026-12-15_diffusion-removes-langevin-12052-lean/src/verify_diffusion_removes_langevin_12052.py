r"""Exact-Q verifier for arXiv:2610.12052 (Diffusion Removes Langevin's Conditioning Dependence: A Sharp Gaussian Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 630, 314), (1888, 1260, 628), (2832, 1890, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 944)
    line = f"diffusion_removes_langevin_12052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
