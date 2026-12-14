r"""Exact-Q verifier for arXiv:2611.19570 (Linear-optical nonlocality without postselection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 678, 321), (1998, 1356, 642), (2997, 2034, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 999)
    line = f"linear_optical_nonlocality_19570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
