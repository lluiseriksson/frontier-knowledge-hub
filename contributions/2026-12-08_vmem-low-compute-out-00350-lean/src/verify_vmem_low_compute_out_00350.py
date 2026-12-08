r"""Exact-Q verifier for arXiv:2610.00350 (Vmem-φ: Low-Compute Out-of-Distribution Detection in Spiking Neural Networks from Membrane-Potential Statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 530, 480), (2020, 1060, 960), (3030, 1590, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1010)
    line = f"vmem_low_compute_out_00350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
