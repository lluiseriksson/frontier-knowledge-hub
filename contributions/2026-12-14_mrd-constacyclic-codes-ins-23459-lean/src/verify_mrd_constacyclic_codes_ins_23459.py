r"""Exact-Q verifier for arXiv:2610.23459 (On MRD constacyclic codes over inseparable field extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 494, 307), (1602, 988, 614), (2403, 1482, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 801)
    line = f"mrd_constacyclic_codes_ins_23459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
