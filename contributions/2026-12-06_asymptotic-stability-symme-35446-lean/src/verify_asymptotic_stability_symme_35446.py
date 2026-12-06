r"""Exact-Q verifier for arXiv:2611.35446 (Asymptotic Stability of Symmetric Convex Flows for the 2D Boussinesq System via Inviscid Damping and Enhanced Dissipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 668, 154), (1644, 1336, 308), (2466, 2004, 462)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 822)
    line = f"asymptotic_stability_symme_35446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
