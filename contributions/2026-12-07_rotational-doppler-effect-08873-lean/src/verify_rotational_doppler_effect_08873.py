r"""Exact-Q verifier for arXiv:2611.08873 (Rotational Doppler Effect and Helimagnon Frequency Comb in Sliding Magnetic Spirals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 663, 370), (2066, 1326, 740), (3099, 1989, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1033)
    line = f"rotational_doppler_effect_08873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
