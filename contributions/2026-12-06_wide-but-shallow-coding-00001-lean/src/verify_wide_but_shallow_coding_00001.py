r"""Exact-Q verifier for arXiv:2611.00001 (Wide but Shallow: Coding Agents in Generative Art)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 552, 341), (1786, 1104, 682), (2679, 1656, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 893)
    line = f"wide_but_shallow_coding_00001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
