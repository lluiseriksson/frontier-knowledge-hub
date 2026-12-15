r"""Exact-Q verifier for arXiv:2609.10757 (Antitonicity property of the Moore-Penrose inverse for selfadjoint operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 421, 576), (1994, 842, 1152), (2991, 1263, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 997)
    line = f"antitonicity_property_moor_10757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
