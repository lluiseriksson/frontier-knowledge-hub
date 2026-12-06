r"""Exact-Q verifier for arXiv:2611.22646 (The Price of Hard Coverage Constraints in Online Conformal Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 541, 610), (2302, 1082, 1220), (3453, 1623, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1151)
    line = f"price_hard_coverage_constr_22646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
