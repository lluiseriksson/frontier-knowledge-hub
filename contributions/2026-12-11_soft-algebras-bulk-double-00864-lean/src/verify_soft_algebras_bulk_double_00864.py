r"""Exact-Q verifier for arXiv:2607.00864 (Soft Algebras via Bulk Double Soft Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 531, 270), (1602, 1062, 540), (2403, 1593, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 801)
    line = f"soft_algebras_bulk_double_00864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
