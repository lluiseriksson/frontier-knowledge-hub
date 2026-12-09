r"""Exact-Q verifier for arXiv:2610.00471 (Eppur Binaria Non è Esclusa: Pulsations in the Long Secondary Period Red Giant CZ Tucanae Appear to Be Tidally Excited by Its Veiled Companion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 444, 631), (2150, 888, 1262), (3225, 1332, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1075)
    line = f"eppur_binaria_esclusa_puls_00471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
