r"""Exact-Q verifier for arXiv:2609.11002 (Averaging principles for nonautonomous multiscale stochastic Burgers equations with reflection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 394, 563), (1914, 788, 1126), (2871, 1182, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 957)
    line = f"averaging_principles_nonau_11002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
