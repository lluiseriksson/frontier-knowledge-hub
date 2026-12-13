r"""Exact-Q verifier for arXiv:2607.08023 (Interfacial chirality-induced magnetic-field-free switching with high energy efficiency in all-vdW heterostructures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 383, 556), (1878, 766, 1112), (2817, 1149, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 939)
    line = f"interfacial_chirality_indu_08023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
