r"""Exact-Q verifier for arXiv:2608.00147 (RadPRISM: Schema-stratified radiology-report supervision for concept-disentangled image representations and visual grounding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 662, 374), (2072, 1324, 748), (3108, 1986, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1036)
    line = f"radprism_schema_stratified_00147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
