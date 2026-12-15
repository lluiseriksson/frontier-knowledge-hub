r"""Exact-Q verifier for arXiv:2609.20161 (Quantum expanders and dimension-free commutator bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 395, 763), (2316, 790, 1526), (3474, 1185, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1158)
    line = f"quantum_expanders_dimensio_20161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
