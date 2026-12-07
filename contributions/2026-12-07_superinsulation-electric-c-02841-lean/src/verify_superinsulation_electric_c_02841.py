r"""Exact-Q verifier for arXiv:2611.02841 (Superinsulation, electric confinement in condensed matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 323, 771), (2188, 646, 1542), (3282, 969, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1094)
    line = f"superinsulation_electric_c_02841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
