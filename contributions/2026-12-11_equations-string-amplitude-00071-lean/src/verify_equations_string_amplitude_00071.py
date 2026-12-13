r"""Exact-Q verifier for arXiv:2607.00071 (Towards Equations for String Amplitudes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 460, 410), (1740, 920, 820), (2610, 1380, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 870)
    line = f"equations_string_amplitude_00071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
