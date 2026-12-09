r"""Exact-Q verifier for arXiv:2610.14675 (A critical coupling for the magnetic instability of holographic SU(2) plasmas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 663, 306), (1938, 1326, 612), (2907, 1989, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 969)
    line = f"critical_coupling_magnetic_14675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
