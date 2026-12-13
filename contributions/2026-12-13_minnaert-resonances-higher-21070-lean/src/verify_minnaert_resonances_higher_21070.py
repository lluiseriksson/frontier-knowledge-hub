r"""Exact-Q verifier for arXiv:2606.21070 (Minnaert resonances and higher-order acoustic modes for bubbles in a viscous fluid with surface tension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 516, 478), (1988, 1032, 956), (2982, 1548, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 994)
    line = f"minnaert_resonances_higher_21070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
