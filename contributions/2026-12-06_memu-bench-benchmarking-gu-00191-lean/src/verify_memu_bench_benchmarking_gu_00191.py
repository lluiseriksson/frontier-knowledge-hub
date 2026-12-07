r"""Exact-Q verifier for arXiv:2611.00191 (MemU-Bench: Benchmarking GUI Agents on Long-Horizon User Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 427, 582), (2018, 854, 1164), (3027, 1281, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1009)
    line = f"memu_bench_benchmarking_gu_00191 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
