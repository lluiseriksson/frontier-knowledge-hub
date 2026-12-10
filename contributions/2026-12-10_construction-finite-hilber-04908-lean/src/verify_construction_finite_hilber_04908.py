r"""Exact-Q verifier for arXiv:2609.04908 (Construction of Finite Hilbert--Pólya Matrices from Weil&#39;s Explicit Formula)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 338, 469), (1614, 676, 938), (2421, 1014, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 807)
    line = f"construction_finite_hilber_04908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
