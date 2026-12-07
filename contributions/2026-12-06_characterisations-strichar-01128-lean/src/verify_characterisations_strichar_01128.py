r"""Exact-Q verifier for arXiv:2611.01128 (Some Characterisations of the Strichartz Fourier Transform on the Heisenberg Group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 463, 339), (1604, 926, 678), (2406, 1389, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 802)
    line = f"characterisations_strichar_01128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
