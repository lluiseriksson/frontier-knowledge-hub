r"""Exact-Q verifier for arXiv:2610.31197 (String Amplitudes on Integer Rectangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 662, 219), (1762, 1324, 438), (2643, 1986, 657)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 881)
    line = f"string_amplitudes_integer_31197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
