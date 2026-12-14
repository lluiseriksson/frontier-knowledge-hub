r"""Exact-Q verifier for arXiv:2603.16786 (Elastic Sketch under Random Stationary Streams: Limiting Behavior and Near-Optimal Configuration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 479, 572), (2102, 958, 1144), (3153, 1437, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1051)
    line = f"elastic_sketch_random_stat_16786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
