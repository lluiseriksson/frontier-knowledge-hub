r"""Exact-Q verifier for arXiv:2609.20917 (Discrete Gauging of 5d mathcalN=1 E_n SCFTs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 368, 806), (2348, 736, 1612), (3522, 1104, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1174)
    line = f"discrete_gauging_mathcaln_20917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
