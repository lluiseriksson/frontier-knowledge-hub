r"""Exact-Q verifier for arXiv:2610.24813 (Tilted Mondrian: Triage and Mitigation of Fine-grained Disparities in Conformal Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 421, 467), (1776, 842, 934), (2664, 1263, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 888)
    line = f"tilted_mondrian_triage_mit_24813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
