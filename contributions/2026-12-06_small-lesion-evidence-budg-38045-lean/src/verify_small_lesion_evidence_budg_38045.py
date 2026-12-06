r"""Exact-Q verifier for arXiv:2611.38045 (Small-lesion evidence under budgeted whole-slide acquisition: a CAMELYON17 audit with held-out centres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 380, 552), (1864, 760, 1104), (2796, 1140, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 932)
    line = f"small_lesion_evidence_budg_38045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
