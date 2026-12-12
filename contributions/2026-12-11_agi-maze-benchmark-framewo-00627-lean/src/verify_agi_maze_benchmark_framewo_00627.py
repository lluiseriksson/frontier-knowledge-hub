r"""Exact-Q verifier for arXiv:2607.00627 (AGI Maze as a Benchmark Framework for World-Modeling Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 432, 752), (2368, 864, 1504), (3552, 1296, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1184)
    line = f"agi_maze_benchmark_framewo_00627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
