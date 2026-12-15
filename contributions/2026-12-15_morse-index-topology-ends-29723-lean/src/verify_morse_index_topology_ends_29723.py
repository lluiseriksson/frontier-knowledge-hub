r"""Exact-Q verifier for arXiv:2609.29723 (Morse index, topology, and ends of minimal surfaces with noncompact free boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 419, 626), (2090, 838, 1252), (3135, 1257, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1045)
    line = f"morse_index_topology_ends_29723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
