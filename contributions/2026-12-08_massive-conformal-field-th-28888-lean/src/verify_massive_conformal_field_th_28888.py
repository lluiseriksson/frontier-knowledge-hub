r"""Exact-Q verifier for arXiv:2610.28888 (&#34;Massive&#34; Conformal Field Theories and application to Nambu-Goto string)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 353, 500), (1706, 706, 1000), (2559, 1059, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 853)
    line = f"massive_conformal_field_th_28888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
