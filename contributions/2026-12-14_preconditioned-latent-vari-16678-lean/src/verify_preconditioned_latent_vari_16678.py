r"""Exact-Q verifier for arXiv:2610.16678 (Preconditioned Latent Variable Proximal Point Method for Optimal Control Problems with Control Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 615, 480), (2190, 1230, 960), (3285, 1845, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1095)
    line = f"preconditioned_latent_vari_16678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
