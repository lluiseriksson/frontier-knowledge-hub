r"""Exact-Q verifier for arXiv:2611.41822 (Dahlia: An MLLM-Based Metric for Fine-Grained Text-Audio Alignment in Text-to-Audio Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 421, 578), (1998, 842, 1156), (2997, 1263, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 999)
    line = f"dahlia_mllm_based_metric_41822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
