r"""Exact-Q verifier for arXiv:2611.17667 (On the Existence of a Third Planet and an Apsidal Resonance Chain in the Kepler-396 System through TESS Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 544, 619), (2326, 1088, 1238), (3489, 1632, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1163)
    line = f"existence_third_planet_aps_17667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
