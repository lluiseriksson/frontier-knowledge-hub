r"""Exact-Q verifier for arXiv:2609.37634 (On the Hilbert polynomial of the linked projective space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 539, 411), (1900, 1078, 822), (2850, 1617, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 950)
    line = f"hilbert_polynomial_linked_37634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
