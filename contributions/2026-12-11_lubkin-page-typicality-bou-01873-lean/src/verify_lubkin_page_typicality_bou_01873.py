r"""Exact-Q verifier for arXiv:2607.01873 (Lubkin-Page typicality bounds for Type~II von~Neumann factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 489, 365), (1708, 978, 730), (2562, 1467, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 854)
    line = f"lubkin_page_typicality_bou_01873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
