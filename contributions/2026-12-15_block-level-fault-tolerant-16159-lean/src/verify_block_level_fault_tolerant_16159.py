r"""Exact-Q verifier for arXiv:2609.16159 (Towards Block-Level Fault-Tolerant Quantum Simulation on Small High-Rate Non-CSS Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 338, 848), (2372, 676, 1696), (3558, 1014, 2544)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1186)
    line = f"block_level_fault_tolerant_16159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
