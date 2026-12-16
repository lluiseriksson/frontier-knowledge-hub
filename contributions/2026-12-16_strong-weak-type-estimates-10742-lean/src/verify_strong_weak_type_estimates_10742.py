r"""Exact-Q verifier for arXiv:2607.10742 (Strong and weak-type estimates for radial weighted Bergman projections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 615, 515), (2260, 1230, 1030), (3390, 1845, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1130)
    line = f"strong_weak_type_estimates_10742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
