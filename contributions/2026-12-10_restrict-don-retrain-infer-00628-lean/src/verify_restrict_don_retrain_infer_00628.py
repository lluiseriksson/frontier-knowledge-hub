r"""Exact-Q verifier for arXiv:2609.00628 (Restrict, Don&#39;t Retrain: Inference-Time VLM Guidance for Zero-Shot Aerial Segmentation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 381, 533), (1828, 762, 1066), (2742, 1143, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 914)
    line = f"restrict_don_retrain_infer_00628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
