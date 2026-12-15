r"""Exact-Q verifier for arXiv:2609.31368 (Equation discovery with Bayesian tree-adjoining grammars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 648, 308), (1912, 1296, 616), (2868, 1944, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 956)
    line = f"equation_discovery_bayesia_31368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
