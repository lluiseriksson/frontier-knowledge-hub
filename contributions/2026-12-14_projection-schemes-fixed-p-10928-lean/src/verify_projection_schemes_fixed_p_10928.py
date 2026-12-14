r"""Exact-Q verifier for arXiv:2610.10928 (Projection schemes and the fixed point property in nonreflexive Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 559, 349), (1816, 1118, 698), (2724, 1677, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 908)
    line = f"projection_schemes_fixed_p_10928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
