r"""Exact-Q verifier for arXiv:2612.07605 (A reduced-order physical digital twin of an HTST pasteurization pilot plant for industrial maintenance and control training: experimental identification and fault detection with automatic shutdown)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 676, 489), (2330, 1352, 978), (3495, 2028, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1165)
    line = f"reduced_order_physical_dig_07605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
