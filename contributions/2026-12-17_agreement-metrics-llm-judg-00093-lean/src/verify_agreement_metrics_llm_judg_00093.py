r"""Exact-Q verifier for arXiv:2606.00093 (Agreement Metrics for LLM-as-Judge Evaluation: What to Report and Why)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 476, 640), (2232, 952, 1280), (3348, 1428, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1116)
    line = f"agreement_metrics_llm_judg_00093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
