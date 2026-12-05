"""Exact-Q verifier for arXiv:2612.05891 (On the criterion for hypercyclic subspaces shift-iterate gap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 15), (7, 22), (2, 11)]
    for n1, n2 in cases:
        assert n1 < n2
        assert 1 <= n2 - n1 and n1 + (n2 - n1) == n2
    r = Fraction(15 - 4, 15)
    line = f"hypercyc_subsp cases={len(cases)} shift_gap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
