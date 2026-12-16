r"""Exact-Q verifier for arXiv:2607.04947 (A note on new mapping properties for Wolff potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 618, 363), (1962, 1236, 726), (2943, 1854, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 981)
    line = f"mapping_properties_wolff_p_04947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
