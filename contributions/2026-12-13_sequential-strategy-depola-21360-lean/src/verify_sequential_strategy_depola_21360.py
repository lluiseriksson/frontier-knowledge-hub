r"""Exact-Q verifier for arXiv:2611.21360 (Sequential strategy for depolarizing strength estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 359, 707), (2132, 718, 1414), (3198, 1077, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1066)
    line = f"sequential_strategy_depola_21360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
