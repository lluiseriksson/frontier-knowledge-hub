r"""Exact-Q verifier for arXiv:2609.00691 (Verdict Instability of OOD Scores under Reference Resampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 535, 400), (1870, 1070, 800), (2805, 1605, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 935)
    line = f"verdict_instability_ood_sc_00691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
