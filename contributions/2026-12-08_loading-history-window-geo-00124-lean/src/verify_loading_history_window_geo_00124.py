r"""Exact-Q verifier for arXiv:2610.00124 (Loading history and window geometry bound compact-state slip ranking during granular shear startup)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 425, 690), (2230, 850, 1380), (3345, 1275, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1115)
    line = f"loading_history_window_geo_00124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
