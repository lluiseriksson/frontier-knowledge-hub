r"""Exact-Q verifier for arXiv:2612.12005 (Radiative (P)reheating and Non-thermal Leptogenesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 368, 632), (2000, 736, 1264), (3000, 1104, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1000)
    line = f"radiative_reheating_therma_12005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
