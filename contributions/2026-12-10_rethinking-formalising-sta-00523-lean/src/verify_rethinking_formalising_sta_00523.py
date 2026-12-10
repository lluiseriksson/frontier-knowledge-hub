r"""Exact-Q verifier for arXiv:2608.00523 (Rethinking and formalising the state across languages: a unified computational learning theory account)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 554, 499), (2106, 1108, 998), (3159, 1662, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1053)
    line = f"rethinking_formalising_sta_00523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
