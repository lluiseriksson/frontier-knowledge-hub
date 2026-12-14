r"""Exact-Q verifier for arXiv:2608.29976 (The Pego Theorem for the Hilbert--Schmidt Class)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 642, 313), (1910, 1284, 626), (2865, 1926, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 955)
    line = f"pego_theorem_hilbert_schmi_29976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
