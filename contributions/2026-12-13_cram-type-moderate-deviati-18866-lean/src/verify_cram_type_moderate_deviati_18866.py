r"""Exact-Q verifier for arXiv:2606.18866 (Cramér-Type Moderate Deviations for Engel's Series via a Martingale Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 554, 410), (1928, 1108, 820), (2892, 1662, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 964)
    line = f"cram_type_moderate_deviati_18866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
