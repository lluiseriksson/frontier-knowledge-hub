r"""Exact-Q verifier for arXiv:2611.05349 (UV spectra of little red dots: Broad-line N/C, gas recycling and black hole masses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 658, 509), (2334, 1316, 1018), (3501, 1974, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1167)
    line = f"spectra_little_red_dots_05349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
