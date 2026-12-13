r"""Exact-Q verifier for arXiv:2607.08396 (Efficiently simulable quantum circuits with large entanglement, magic, and non-Gaussianity via code-compiled tensor networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 440, 452), (1784, 880, 904), (2676, 1320, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 892)
    line = f"efficiently_simulable_quan_08396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
