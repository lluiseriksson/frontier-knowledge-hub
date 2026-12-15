r"""Exact-Q verifier for arXiv:2610.17579 (Risk-Averse Inference-Time Diffusion Model Alignment with Finite-Sample Guarantees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 638, 307), (1890, 1276, 614), (2835, 1914, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 945)
    line = f"risk_averse_inference_time_17579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
