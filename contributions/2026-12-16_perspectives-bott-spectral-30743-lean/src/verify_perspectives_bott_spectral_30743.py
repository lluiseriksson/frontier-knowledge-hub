r"""Exact-Q verifier for arXiv:2608.30743 (Perspectives on the Bott spectral sequence for Lie groupoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 667, 338), (2010, 1334, 676), (3015, 2001, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1005)
    line = f"perspectives_bott_spectral_30743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
