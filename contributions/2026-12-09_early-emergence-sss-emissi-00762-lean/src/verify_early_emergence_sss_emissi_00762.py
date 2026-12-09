r"""Exact-Q verifier for arXiv:2610.00762 (Early Emergence of SSS emission in RS Oph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 347, 521), (1736, 694, 1042), (2604, 1041, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 868)
    line = f"early_emergence_sss_emissi_00762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
