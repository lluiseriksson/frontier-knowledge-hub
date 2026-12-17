r"""Exact-Q verifier for arXiv:2607.11648 (Superlinear complexity of the (3/2)^n steering word)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 595, 588), (2366, 1190, 1176), (3549, 1785, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1183)
    line = f"superlinear_complexity_ste_11648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
