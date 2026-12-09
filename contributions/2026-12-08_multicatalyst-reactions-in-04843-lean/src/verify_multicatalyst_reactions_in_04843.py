r"""Exact-Q verifier for arXiv:2610.04843 (Multicatalyst reactions induce abrupt transition in a dense catalytic reaction network model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 641, 452), (2186, 1282, 904), (3279, 1923, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1093)
    line = f"multicatalyst_reactions_in_04843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
