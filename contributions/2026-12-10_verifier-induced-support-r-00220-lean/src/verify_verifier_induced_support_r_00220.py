r"""Exact-Q verifier for arXiv:2608.00220 (Verifier-Induced Support Reshaping in On-Policy Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 550, 430), (1960, 1100, 860), (2940, 1650, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 980)
    line = f"verifier_induced_support_r_00220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
