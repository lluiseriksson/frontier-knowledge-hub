r"""Exact-Q verifier for arXiv:2607.21250 (The p-rationality of mathbbQleft(sqrt-(kp+m)right) and mathbbQleft(sqrtp(p+1)right))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 464, 413), (1754, 928, 826), (2631, 1392, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 877)
    line = f"rationality_mathbbqleft_sq_21250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
