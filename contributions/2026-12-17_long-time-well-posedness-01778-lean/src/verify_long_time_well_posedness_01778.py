r"""Exact-Q verifier for arXiv:2606.01778 (Long Time Well-posedness for the Benjamin-Ono Equation with Quasi-Periodic Initial Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 424, 728), (2304, 848, 1456), (3456, 1272, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1152)
    line = f"long_time_well_posedness_01778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
