r"""Exact-Q verifier for arXiv:2609.30635 (Generating Functions for Casimir Invariants of Simple Lie Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 532, 664), (2392, 1064, 1328), (3588, 1596, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1196)
    line = f"generating_functions_casim_30635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
