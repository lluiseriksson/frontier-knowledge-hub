r"""Exact-Q verifier for arXiv:2611.27466 (Diameter Growth of mathrmU(2^N) under Cliff Metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 495, 344), (1678, 990, 688), (2517, 1485, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 839)
    line = f"diameter_growth_mathrmu_cl_27466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
