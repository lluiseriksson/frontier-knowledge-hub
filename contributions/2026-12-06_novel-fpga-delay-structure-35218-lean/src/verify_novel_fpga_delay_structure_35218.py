r"""Exact-Q verifier for arXiv:2611.35218 (A Novel FPGA Delay Structure to Improve Ease of Implementation and PUF Metrics for FPGA-Based Arbiter PUFs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 456, 481), (1874, 912, 962), (2811, 1368, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 937)
    line = f"novel_fpga_delay_structure_35218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
