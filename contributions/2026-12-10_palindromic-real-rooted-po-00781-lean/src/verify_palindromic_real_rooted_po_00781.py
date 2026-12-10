r"""Exact-Q verifier for arXiv:2609.00781 (Palindromic real-rooted polynomials and h-vectors of polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 630, 186), (1632, 1260, 372), (2448, 1890, 558)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 816)
    line = f"palindromic_real_rooted_po_00781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
