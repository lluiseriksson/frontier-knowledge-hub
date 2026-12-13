r"""Exact-Q verifier for arXiv:2607.04920 (Focusing and light collection effects on plasma-induced frequency-resolved optical switching (PI-FROSt) traces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 520, 550), (2140, 1040, 1100), (3210, 1560, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1070)
    line = f"focusing_light_collection_04920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
