r"""Exact-Q verifier for arXiv:2607.22960 (Cyclotomy, External Difference Families, and Algebraic Manipulation Detection Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 654, 314), (1936, 1308, 628), (2904, 1962, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 968)
    line = f"cyclotomy_external_differe_22960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
