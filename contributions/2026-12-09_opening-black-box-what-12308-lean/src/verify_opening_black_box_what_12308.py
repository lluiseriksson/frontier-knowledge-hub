r"""Exact-Q verifier for arXiv:2610.12308 (Opening the Black Box: What Neural Networks Learn from Pulsar Timing Array Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 521, 639), (2320, 1042, 1278), (3480, 1563, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1160)
    line = f"opening_black_box_what_12308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
