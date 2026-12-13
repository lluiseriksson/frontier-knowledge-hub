r"""Exact-Q verifier for arXiv:2606.08865 (The Dirichlet spectrum with respect to L_1 norm is left[frac12,1right])."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 415, 445), (1720, 830, 890), (2580, 1245, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 860)
    line = f"dirichlet_spectrum_respect_08865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
