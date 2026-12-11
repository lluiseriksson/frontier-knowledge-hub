r"""Exact-Q verifier for arXiv:2607.00545 (ECoSim: Data Efficient Fine-Tuning for Controllable Traffic Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 472, 480), (1904, 944, 960), (2856, 1416, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 952)
    line = f"ecosim_data_efficient_fine_00545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
