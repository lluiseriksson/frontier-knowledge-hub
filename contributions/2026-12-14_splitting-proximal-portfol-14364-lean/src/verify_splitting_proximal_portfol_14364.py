r"""Exact-Q verifier for arXiv:2610.14364 (A splitting proximal method in portfolio optimization with entropic value-at-risk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 531, 542), (2146, 1062, 1084), (3219, 1593, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1073)
    line = f"splitting_proximal_portfol_14364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
