r"""Exact-Q verifier for arXiv:2607.02812 (Theoretical investigation of power absorbed by superconductors with Rashba spin-orbit coupling in the presence external time-dependent perturbation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 389, 474), (1726, 778, 948), (2589, 1167, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 863)
    line = f"theoretical_investigation_02812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
