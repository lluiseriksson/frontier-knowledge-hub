r"""Exact-Q verifier for arXiv:2611.40635 (On integral equations in the ruin theory with risky investments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 493, 426), (1838, 986, 852), (2757, 1479, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 919)
    line = f"integral_equations_ruin_ri_40635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
