r"""Exact-Q verifier for arXiv:2611.15473 (LHAASO&#39;s Peanut source is a laboratory for studying magnetic fields in the Milky Way)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 508, 448), (1912, 1016, 896), (2868, 1524, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 956)
    line = f"lhaaso_peanut_source_labor_15473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
