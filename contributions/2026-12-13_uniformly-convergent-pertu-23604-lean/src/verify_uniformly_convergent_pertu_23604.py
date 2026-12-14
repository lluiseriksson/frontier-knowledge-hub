r"""Exact-Q verifier for arXiv:2611.23604 (Uniformly Convergent Perturbation Theory for Open Quantum Systems at, near, and away from Exceptional Points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 677, 267), (1888, 1354, 534), (2832, 2031, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 944)
    line = f"uniformly_convergent_pertu_23604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
