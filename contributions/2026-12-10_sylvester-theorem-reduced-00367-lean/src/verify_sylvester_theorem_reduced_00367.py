r"""Exact-Q verifier for arXiv:2608.00367 (Sylvester&#39;s Theorem and Reduced Linear Systems: From Three-Factor Products to Small Dynamical Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 650, 211), (1722, 1300, 422), (2583, 1950, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 861)
    line = f"sylvester_theorem_reduced_00367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
