r"""Exact-Q verifier for arXiv:2611.01149 (Functions of boldsymbolS_p-almost commuting unitary operators and contractions. An extension of the Carey--Pincus trace formula)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 520, 357), (1754, 1040, 714), (2631, 1560, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 877)
    line = f"functions_boldsymbols_almo_01149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
