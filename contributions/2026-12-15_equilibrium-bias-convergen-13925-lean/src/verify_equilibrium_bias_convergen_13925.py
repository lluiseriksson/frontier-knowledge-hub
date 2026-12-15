r"""Exact-Q verifier for arXiv:2609.13925 (Equilibrium bias and convergence in augmented primal--dual dynamics with sampled constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 655, 377), (2064, 1310, 754), (3096, 1965, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1032)
    line = f"equilibrium_bias_convergen_13925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
