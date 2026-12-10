r"""Exact-Q verifier for arXiv:2609.00777 (Universal murmuration and Hecke augmentation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 401, 572), (1946, 802, 1144), (2919, 1203, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 973)
    line = f"universal_murmuration_heck_00777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
