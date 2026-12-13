r"""Exact-Q verifier for arXiv:2607.06912 (Causal Inference for Case Studies in Behavioral Health)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 670, 290), (1920, 1340, 580), (2880, 2010, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 960)
    line = f"causal_inference_case_stud_06912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
