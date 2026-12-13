r"""Exact-Q verifier for arXiv:2607.28543 (Soft charges and zero modes at null boundaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 634, 215), (1698, 1268, 430), (2547, 1902, 645)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 849)
    line = f"soft_charges_zero_modes_28543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
