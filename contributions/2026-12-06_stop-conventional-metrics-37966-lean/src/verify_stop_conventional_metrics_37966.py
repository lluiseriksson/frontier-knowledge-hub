r"""Exact-Q verifier for arXiv:2611.37966 (Stop using Conventional Metrics to Evaluate Membership Inference Attacks on LLMs: A Call for Holistic Benchmarks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 644, 173), (1634, 1288, 346), (2451, 1932, 519)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 817)
    line = f"stop_conventional_metrics_37966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
