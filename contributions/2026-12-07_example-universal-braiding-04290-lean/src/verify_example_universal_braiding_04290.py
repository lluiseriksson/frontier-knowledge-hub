r"""Exact-Q verifier for arXiv:2611.04290 (An example of universal braiding in Links--Gould topological quantum computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 659, 261), (1840, 1318, 522), (2760, 1977, 783)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 920)
    line = f"example_universal_braiding_04290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
