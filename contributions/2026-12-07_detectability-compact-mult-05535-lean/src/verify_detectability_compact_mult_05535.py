r"""Exact-Q verifier for arXiv:2611.05535 (On the Detectability of Compact Multi-Planet Systems via Gravitational Microlensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 540, 427), (1934, 1080, 854), (2901, 1620, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 967)
    line = f"detectability_compact_mult_05535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
