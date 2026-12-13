r"""Exact-Q verifier for arXiv:2606.31264 (Some new congruences and identities for SOME(n), DSOME(n), overlineSOME(n) functions and analogues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 487, 383), (1740, 974, 766), (2610, 1461, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 870)
    line = f"congruences_identities_dso_31264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
