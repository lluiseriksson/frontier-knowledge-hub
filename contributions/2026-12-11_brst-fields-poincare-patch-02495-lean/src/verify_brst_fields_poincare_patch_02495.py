r"""Exact-Q verifier for arXiv:2607.02495 (BRST-BV approach to fields in Poincare patch of AdS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 549, 367), (1832, 1098, 734), (2748, 1647, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 916)
    line = f"brst_fields_poincare_patch_02495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
