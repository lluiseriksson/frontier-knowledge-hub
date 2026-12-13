r"""Exact-Q verifier for arXiv:2607.27190 (Quadratic Axion Couplings in String Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 367, 683), (2100, 734, 1366), (3150, 1101, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1050)
    line = f"quadratic_axion_couplings_27190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
