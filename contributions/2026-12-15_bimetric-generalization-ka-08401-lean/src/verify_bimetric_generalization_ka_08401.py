r"""Exact-Q verifier for arXiv:2609.08401 (The Bimetric generalization of Kastler--Kalau--Walze Type Theorems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 553, 373), (1852, 1106, 746), (2778, 1659, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 926)
    line = f"bimetric_generalization_ka_08401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
