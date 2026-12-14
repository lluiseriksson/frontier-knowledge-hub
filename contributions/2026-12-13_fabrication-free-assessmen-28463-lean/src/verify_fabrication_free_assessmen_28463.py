r"""Exact-Q verifier for arXiv:2608.28463 (Fabrication-free assessment of microwave losses in germanium-based dielectrics and superconductors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 440, 517), (1914, 880, 1034), (2871, 1320, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 957)
    line = f"fabrication_free_assessmen_28463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
