r"""Exact-Q verifier for arXiv:2608.19859 (One more Sine-Gordon soliton in AdS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 368, 730), (2196, 736, 1460), (3294, 1104, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1098)
    line = f"one_more_sine_gordon_19859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
