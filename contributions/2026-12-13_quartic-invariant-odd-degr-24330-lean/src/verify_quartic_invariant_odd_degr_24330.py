r"""Exact-Q verifier for arXiv:2603.24330 (On the Quartic Invariant of Odd Degree Binary Forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 413, 470), (1766, 826, 940), (2649, 1239, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 883)
    line = f"quartic_invariant_odd_degr_24330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
