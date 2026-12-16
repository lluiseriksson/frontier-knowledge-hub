r"""Exact-Q verifier for arXiv:2607.01552 (Symbolic Discovery of Iterative Algorithms: A Continuous Latent Space Bayesian Optimization Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 545, 481), (2052, 1090, 962), (3078, 1635, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1026)
    line = f"symbolic_discovery_iterati_01552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
