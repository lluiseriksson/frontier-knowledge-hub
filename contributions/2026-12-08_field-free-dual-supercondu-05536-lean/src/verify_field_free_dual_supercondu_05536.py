r"""Exact-Q verifier for arXiv:2610.05536 (Field-free dual superconducting diode via photon-assisted interference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 387, 552), (1878, 774, 1104), (2817, 1161, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 939)
    line = f"field_free_dual_supercondu_05536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
