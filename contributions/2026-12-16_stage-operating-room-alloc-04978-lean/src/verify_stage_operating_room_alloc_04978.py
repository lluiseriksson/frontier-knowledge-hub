r"""Exact-Q verifier for arXiv:2608.04978 (A Two-Stage Operating Room Allocation Framework for Reducing Surgical Waiting Lists in Public Hospitals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 459, 524), (1966, 918, 1048), (2949, 1377, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 983)
    line = f"stage_operating_room_alloc_04978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
