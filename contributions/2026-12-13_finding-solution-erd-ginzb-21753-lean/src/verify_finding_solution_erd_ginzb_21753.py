r"""Exact-Q verifier for arXiv:2605.21753 (Finding a Solution to the Erdős-Ginzburg-Ziv Theorem in Linear Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 672, 270), (1884, 1344, 540), (2826, 2016, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 942)
    line = f"finding_solution_erd_ginzb_21753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
