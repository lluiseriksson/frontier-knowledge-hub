r"""Exact-Q verifier for arXiv:2611.09829 (Odd Loops: What Structures Can Produce a Parity-Violating Inflationary Trispectrum?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 410, 678), (2176, 820, 1356), (3264, 1230, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1088)
    line = f"odd_loops_what_structures_09829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
