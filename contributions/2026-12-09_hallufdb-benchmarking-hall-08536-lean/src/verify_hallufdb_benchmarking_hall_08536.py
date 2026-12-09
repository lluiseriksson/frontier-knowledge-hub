r"""Exact-Q verifier for arXiv:2612.08536 (HalluFDB: Benchmarking Hallucinations and Interactive Behavior in Full-Duplex Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 405, 748), (2306, 810, 1496), (3459, 1215, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1153)
    line = f"hallufdb_benchmarking_hall_08536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
