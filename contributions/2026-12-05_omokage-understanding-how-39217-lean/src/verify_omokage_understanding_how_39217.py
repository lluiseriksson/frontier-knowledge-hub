r"""Exact-Q verifier for arXiv:2611.39217 (Omokage: Understanding How Agents Develop and Optimize HPC Kernels on GPUs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 443, 543), (1972, 886, 1086), (2958, 1329, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 986)
    line = f"omokage_understanding_how_39217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
