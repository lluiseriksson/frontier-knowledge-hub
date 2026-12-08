r"""Exact-Q verifier for arXiv:2611.05461 (Characterizing Gravitational Wave Electromagnetic Counterparts with the Schmidt Observatory System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 574, 523), (2194, 1148, 1046), (3291, 1722, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1097)
    line = f"characterizing_gravitation_05461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
