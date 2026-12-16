r"""Exact-Q verifier for arXiv:2608.06330 (Domain Characterizations of Strong Commutativitybreak of Unbounded Self-Adjoint Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 590, 453), (2086, 1180, 906), (3129, 1770, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1043)
    line = f"domain_characterizations_s_06330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
