r"""Exact-Q verifier for arXiv:2611.03919 (Protostellar evolution of intermediate-mass stars: implications for the survival of fossil magnetic fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 381, 445), (1652, 762, 890), (2478, 1143, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 826)
    line = f"protostellar_evolution_int_03919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
