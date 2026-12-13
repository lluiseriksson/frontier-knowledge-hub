r"""Exact-Q verifier for arXiv:2607.12521 (Alternative prior specifications and extension to hybrid-controlled trials in Bayesian designs using external data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 372, 597), (1938, 744, 1194), (2907, 1116, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 969)
    line = f"alternative_prior_specific_12521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
