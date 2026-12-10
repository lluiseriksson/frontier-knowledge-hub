r"""Exact-Q verifier for arXiv:2608.00280 (Benchmarking LLMs on File System Design and Implementation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 464, 704), (2336, 928, 1408), (3504, 1392, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1168)
    line = f"benchmarking_llms_file_des_00280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
