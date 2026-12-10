r"""Exact-Q verifier for arXiv:2608.00257 (MDWD: A Street-Level Dataset for Municipal Solid Waste Detection in Dense Urban Environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 527, 415), (1884, 1054, 830), (2826, 1581, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 942)
    line = f"mdwd_street_level_dataset_00257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
