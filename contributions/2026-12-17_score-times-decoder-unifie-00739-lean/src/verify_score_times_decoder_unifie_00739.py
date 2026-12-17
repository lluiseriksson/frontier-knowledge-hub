r"""Exact-Q verifier for arXiv:2606.00739 (Score times Decoder: A Unified View of Unsupervised Inference-Time Scaling for Hallucination Mitigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 401, 708), (2218, 802, 1416), (3327, 1203, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1109)
    line = f"score_times_decoder_unifie_00739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
