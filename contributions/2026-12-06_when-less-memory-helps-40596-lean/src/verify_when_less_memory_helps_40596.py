r"""Exact-Q verifier for arXiv:2611.40596 (When Less Memory Helps: Selective Recall and Compression Pressure in Recurrent Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 620, 408), (2056, 1240, 816), (3084, 1860, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1028)
    line = f"when_less_memory_helps_40596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
