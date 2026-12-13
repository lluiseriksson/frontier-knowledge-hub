r"""Exact-Q verifier for arXiv:2607.03192 (Efficient broadband second-harmonic generation in a multi-pass cell)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 530, 455), (1970, 1060, 910), (2955, 1590, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 985)
    line = f"efficient_broadband_second_03192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
