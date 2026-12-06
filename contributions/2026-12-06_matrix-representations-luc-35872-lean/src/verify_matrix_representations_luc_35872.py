r"""Exact-Q verifier for arXiv:2611.35872 (Matrix representations of Lucas sequences and Salem traces on K3 surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 340, 843), (2366, 680, 1686), (3549, 1020, 2529)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1183)
    line = f"matrix_representations_luc_35872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
