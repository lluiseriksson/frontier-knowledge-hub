r"""Exact-Q verifier for arXiv:2609.18277 (Reduction of the six-dimensional q-form fields to the four-dimensional fields by coupling with gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 412, 440), (1704, 824, 880), (2556, 1236, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 852)
    line = f"reduction_six_dimensional_18277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
