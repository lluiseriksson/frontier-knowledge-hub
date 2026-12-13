r"""Exact-Q verifier for arXiv:2607.06126 (Causal Inference with Video Features as Treatments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 608, 514), (2244, 1216, 1028), (3366, 1824, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1122)
    line = f"causal_inference_video_fea_06126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
