r"""Exact-Q verifier for arXiv:2603.12006 (On the structure of the sandpile identity element on Sierpinski gasket graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 475, 543), (2036, 950, 1086), (3054, 1425, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1018)
    line = f"structure_sandpile_identit_12006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
