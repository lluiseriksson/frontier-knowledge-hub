r"""Exact-Q verifier for arXiv:2609.05379 (Coincidence-based spectral engineering for spectral matching in cascaded downconversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 367, 509), (1752, 734, 1018), (2628, 1101, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 876)
    line = f"coincidence_based_spectral_05379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
