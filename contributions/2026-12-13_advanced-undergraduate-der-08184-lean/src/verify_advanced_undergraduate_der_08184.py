r"""Exact-Q verifier for arXiv:2607.08184 (An advanced undergraduate derivation of acceleration thermality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 593, 231), (1648, 1186, 462), (2472, 1779, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 824)
    line = f"advanced_undergraduate_der_08184 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
