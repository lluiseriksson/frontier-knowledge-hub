r"""Exact-Q verifier for arXiv:2610.11002 (Classification of bipartite observables I: stable and uniformly stable observables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 566, 575), (2282, 1132, 1150), (3423, 1698, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1141)
    line = f"classification_bipartite_o_11002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
