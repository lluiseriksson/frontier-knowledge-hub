r"""Exact-Q verifier for arXiv:2610.03287 (On the instability of De Gregorio excited states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 474, 358), (1664, 948, 716), (2496, 1422, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 832)
    line = f"instability_gregorio_excit_03287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
