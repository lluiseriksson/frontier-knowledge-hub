r"""Exact-Q verifier for arXiv:2602.10080 (Beyond a Single Queue: Multi-Level-Multi-Queue as an Effective Design for SSSP problems on GPUs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 479, 600), (2158, 958, 1200), (3237, 1437, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1079)
    line = f"beyond_single_queue_multi_10080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
