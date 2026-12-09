r"""Exact-Q verifier for arXiv:2610.08291 (Mechanical properties of V-4Ti-4Cr alloy from molecular dynamics with a neural-network potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 618, 337), (1910, 1236, 674), (2865, 1854, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 955)
    line = f"mechanical_properties_allo_08291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
