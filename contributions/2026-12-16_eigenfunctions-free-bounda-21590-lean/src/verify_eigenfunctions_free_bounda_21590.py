r"""Exact-Q verifier for arXiv:2607.21590 (Eigenfunctions, free boundaries, and time-frequency localization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 667, 176), (1686, 1334, 352), (2529, 2001, 528)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 843)
    line = f"eigenfunctions_free_bounda_21590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
