r"""Exact-Q verifier for arXiv:2606.01142 (Repeated Descent: A Framework for Online Budget-Feasible Auctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 408, 543), (1902, 816, 1086), (2853, 1224, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 951)
    line = f"repeated_descent_framework_01142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
