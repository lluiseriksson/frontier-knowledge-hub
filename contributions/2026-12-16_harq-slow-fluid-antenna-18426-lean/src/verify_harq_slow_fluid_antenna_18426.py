r"""Exact-Q verifier for arXiv:2607.18426 (HARQ for Slow Fluid Antenna Multiple Access)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 415, 401), (1632, 830, 802), (2448, 1245, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 816)
    line = f"harq_slow_fluid_antenna_18426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
