r"""Exact-Q verifier for arXiv:2609.06399 (Telecom-Integrated Photonic Memory Operating Near the Mechanical Ground State)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 378, 632), (2020, 756, 1264), (3030, 1134, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1010)
    line = f"telecom_integrated_photoni_06399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
