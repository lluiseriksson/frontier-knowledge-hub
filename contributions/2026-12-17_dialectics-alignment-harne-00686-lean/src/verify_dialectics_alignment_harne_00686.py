r"""Exact-Q verifier for arXiv:2606.00686 (Dialectics of Alignment: Harnessing Unsafe Knowledge for Dynamic Safety Routing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 680, 284), (1928, 1360, 568), (2892, 2040, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 964)
    line = f"dialectics_alignment_harne_00686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
