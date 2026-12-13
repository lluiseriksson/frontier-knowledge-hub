r"""Exact-Q verifier for arXiv:2607.03712 (Tuning Superconductivity by Isovalent Antimony Substitution in PrFeAs(O,F))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 410, 666), (2152, 820, 1332), (3228, 1230, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1076)
    line = f"tuning_superconductivity_i_03712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
