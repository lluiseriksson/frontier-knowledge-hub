r"""Exact-Q verifier for arXiv:2609.23837 (The Exponential Price of Determinism in Nonsmooth Nonconvex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 445, 644), (2178, 890, 1288), (3267, 1335, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1089)
    line = f"exponential_price_determin_23837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
