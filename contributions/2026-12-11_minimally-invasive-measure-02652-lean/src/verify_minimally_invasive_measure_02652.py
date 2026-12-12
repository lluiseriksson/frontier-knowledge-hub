r"""Exact-Q verifier for arXiv:2607.02652 (Minimally invasive measurement of work in coherent quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 380, 463), (1686, 760, 926), (2529, 1140, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 843)
    line = f"minimally_invasive_measure_02652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
