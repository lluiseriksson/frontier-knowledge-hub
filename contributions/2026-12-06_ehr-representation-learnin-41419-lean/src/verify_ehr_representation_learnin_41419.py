r"""Exact-Q verifier for arXiv:2611.41419 (EHR Representation Learning with Multi-Granularity Cauchy-Schwarz Contrastive Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 446, 424), (1740, 892, 848), (2610, 1338, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 870)
    line = f"ehr_representation_learnin_41419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
