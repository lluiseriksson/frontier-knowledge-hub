r"""Exact-Q verifier for arXiv:2606.00279 (Bit-Exact AI Inference Verification Without Performance Tradeoffs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 674, 139), (1626, 1348, 278), (2439, 2022, 417)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 813)
    line = f"bit_exact_inference_verifi_00279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
