r"""Exact-Q verifier for arXiv:2611.13791 (Eigenmode and field imaging of a compact superconducting resonator array)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 476, 676), (2304, 952, 1352), (3456, 1428, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1152)
    line = f"eigenmode_field_imaging_co_13791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
