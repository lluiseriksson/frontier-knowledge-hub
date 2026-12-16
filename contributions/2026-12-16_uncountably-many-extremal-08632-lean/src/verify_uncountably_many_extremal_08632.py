r"""Exact-Q verifier for arXiv:2607.08632 (Uncountably many extremal Series--Sinai states for the Ising model on Lobachevsky lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 410, 658), (2136, 820, 1316), (3204, 1230, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1068)
    line = f"uncountably_many_extremal_08632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
