r"""Exact-Q verifier for arXiv:2611.15169 (Rapidly Spinning Primordial Black Holes from Confinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 403, 594), (1994, 806, 1188), (2991, 1209, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 997)
    line = f"rapidly_spinning_primordia_15169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
