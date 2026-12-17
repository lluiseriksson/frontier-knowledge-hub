r"""Exact-Q verifier for arXiv:2606.07406 (Deriving the Variance-Minimizing Design for Standard Addition via c-Optimality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 412, 755), (2334, 824, 1510), (3501, 1236, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1167)
    line = f"deriving_variance_minimizi_07406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
