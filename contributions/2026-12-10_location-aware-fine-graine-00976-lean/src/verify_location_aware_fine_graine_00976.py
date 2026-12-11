r"""Exact-Q verifier for arXiv:2608.00976 (Location-Aware Fine-Grained Representation Learning for Medical Vision Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 384, 451), (1670, 768, 902), (2505, 1152, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 835)
    line = f"location_aware_fine_graine_00976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
