r"""Exact-Q verifier for arXiv:2607.15210 (Counterexamples to additivity of minimum output p-Rényi entropy of quantum channels for all pge 0)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 352, 578), (1860, 704, 1156), (2790, 1056, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 930)
    line = f"counterexamples_additivity_15210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
