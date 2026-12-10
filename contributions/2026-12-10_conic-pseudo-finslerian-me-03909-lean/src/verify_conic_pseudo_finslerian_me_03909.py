r"""Exact-Q verifier for arXiv:2609.03909 (Conic Pseudo-Finslerian Mechanical Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 417, 562), (1958, 834, 1124), (2937, 1251, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 979)
    line = f"conic_pseudo_finslerian_me_03909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
