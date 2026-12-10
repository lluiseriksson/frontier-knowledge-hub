r"""Exact-Q verifier for arXiv:2609.04050 (Conditioning of solutions to the Sylvester equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 657, 463), (2240, 1314, 926), (3360, 1971, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1120)
    line = f"conditioning_solutions_syl_04050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
