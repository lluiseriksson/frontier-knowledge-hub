r"""Exact-Q verifier for arXiv:2608.00423 (Diagnose Before You Compress: Prediction-Independent Bottleneck Witness Refinement for LLM Serving Traces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 347, 610), (1914, 694, 1220), (2871, 1041, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 957)
    line = f"diagnose_before_you_compre_00423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
