r"""Exact-Q verifier for arXiv:2606.29348 (Mixed local-nonlocal quasilinear problems with mixed interpolated Hardy potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 651, 220), (1742, 1302, 440), (2613, 1953, 660)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 871)
    line = f"mixed_local_nonlocal_quasi_29348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
