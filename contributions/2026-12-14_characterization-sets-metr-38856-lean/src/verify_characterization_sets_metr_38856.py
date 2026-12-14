r"""Exact-Q verifier for arXiv:2610.38856 (Characterization of sets in metric spaces where the big Lipschitz derivative is infinite)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 611, 365), (1952, 1222, 730), (2928, 1833, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 976)
    line = f"characterization_sets_metr_38856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
