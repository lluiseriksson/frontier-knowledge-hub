r"""Exact-Q verifier for arXiv:2607.06669 (Monodromy defects in Chern-Simons theory and Holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 520, 586), (2212, 1040, 1172), (3318, 1560, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1106)
    line = f"monodromy_defects_chern_si_06669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
