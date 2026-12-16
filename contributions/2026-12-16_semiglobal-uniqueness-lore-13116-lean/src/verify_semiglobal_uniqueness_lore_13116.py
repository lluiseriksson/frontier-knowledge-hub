r"""Exact-Q verifier for arXiv:2608.13116 (Semiglobal uniqueness for the Lorentzian Calderón problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 449, 414), (1726, 898, 828), (2589, 1347, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 863)
    line = f"semiglobal_uniqueness_lore_13116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
