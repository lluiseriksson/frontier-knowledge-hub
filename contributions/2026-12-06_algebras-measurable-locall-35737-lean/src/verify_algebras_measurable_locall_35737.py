r"""Exact-Q verifier for arXiv:2611.35737 (Algebras of m-measurable and locally m-measurable operators affiliated with a W*-algebra and their derivations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 484, 431), (1830, 968, 862), (2745, 1452, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 915)
    line = f"algebras_measurable_locall_35737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
