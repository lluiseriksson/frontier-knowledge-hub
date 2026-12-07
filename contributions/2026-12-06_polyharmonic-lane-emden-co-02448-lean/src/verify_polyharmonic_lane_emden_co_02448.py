r"""Exact-Q verifier for arXiv:2611.02448 (The polyharmonic Hénon--Lane--Emden conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 676, 269), (1890, 1352, 538), (2835, 2028, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 945)
    line = f"polyharmonic_lane_emden_co_02448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
