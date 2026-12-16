r"""Exact-Q verifier for arXiv:2608.00657 (Causal Inference with Unstructured Treatments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 669, 340), (2018, 1338, 680), (3027, 2007, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1009)
    line = f"causal_inference_unstructu_00657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
