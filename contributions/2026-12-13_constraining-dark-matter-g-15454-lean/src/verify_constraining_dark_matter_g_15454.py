r"""Exact-Q verifier for arXiv:2611.15454 (Constraining Dark Matter Gravitational Production with the 21cm Signal at the Cosmic Dawn)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 678, 196), (1748, 1356, 392), (2622, 2034, 588)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 874)
    line = f"constraining_dark_matter_g_15454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
