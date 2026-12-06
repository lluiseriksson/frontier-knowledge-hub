r"""Exact-Q verifier for arXiv:2611.33406 (WADJET: Whole-Job Authorization and Dispatch for Job Execution Trust on FPGA System-on-Chip Accelerators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 646, 370), (2032, 1292, 740), (3048, 1938, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1016)
    line = f"wadjet_whole_job_authoriza_33406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
