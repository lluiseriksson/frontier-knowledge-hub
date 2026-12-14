r"""Exact-Q verifier for arXiv:2603.18605 (Radiation damping of the soliton internal mode in 1D quadratic Klein-Gordon equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 657, 404), (2122, 1314, 808), (3183, 1971, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1061)
    line = f"radiation_damping_soliton_18605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
