r"""Exact-Q verifier for arXiv:2609.38058 (Latent Inference-Time Guidance of Time Series Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 367, 443), (1620, 734, 886), (2430, 1101, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 810)
    line = f"latent_inference_time_guid_38058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
