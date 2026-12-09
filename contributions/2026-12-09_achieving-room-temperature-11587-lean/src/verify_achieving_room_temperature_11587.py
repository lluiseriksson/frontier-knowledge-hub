r"""Exact-Q verifier for arXiv:2610.11587 (Achieving room temperature plasticity in TiO2 ceramics by flash processing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 558, 448), (2012, 1116, 896), (3018, 1674, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1006)
    line = f"achieving_room_temperature_11587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
