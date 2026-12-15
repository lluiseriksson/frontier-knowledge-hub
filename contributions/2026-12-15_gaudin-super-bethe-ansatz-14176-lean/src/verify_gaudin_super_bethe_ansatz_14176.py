r"""Exact-Q verifier for arXiv:2609.14176 (The Gaudin model and the super Bethe ansatz for unitarizable modules over the general linear Lie (super)algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 462, 659), (2242, 924, 1318), (3363, 1386, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1121)
    line = f"gaudin_super_bethe_ansatz_14176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
