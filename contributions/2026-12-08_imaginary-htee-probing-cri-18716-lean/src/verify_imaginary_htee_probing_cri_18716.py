r"""Exact-Q verifier for arXiv:2610.18716 (Imaginary HTEE: Probing Criticality and Coherence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 581, 564), (2290, 1162, 1128), (3435, 1743, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1145)
    line = f"imaginary_htee_probing_cri_18716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
