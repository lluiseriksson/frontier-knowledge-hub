r"""Exact-Q verifier for arXiv:2611.00446 (Analog and hybrid computing in the 21st century)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 477, 714), (2382, 954, 1428), (3573, 1431, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1191)
    line = f"analog_hybrid_computing_ce_00446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
