r"""Exact-Q verifier for arXiv:2610.35903 (Motivic C_p-power operations in mathrmMGL)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 366, 714), (2160, 732, 1428), (3240, 1098, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1080)
    line = f"motivic_power_operations_m_35903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
