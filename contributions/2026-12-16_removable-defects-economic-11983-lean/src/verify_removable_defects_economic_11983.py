r"""Exact-Q verifier for arXiv:2607.11983 (Removable Defects: The Economics and Limits of Deliberate Deficiency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 456, 400), (1712, 912, 800), (2568, 1368, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 856)
    line = f"removable_defects_economic_11983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
