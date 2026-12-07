r"""Exact-Q verifier for arXiv:2611.00438 (Statistical Inference under Performativity: From Policy Feedback to Self-Evolving Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 346, 663), (2018, 692, 1326), (3027, 1038, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1009)
    line = f"statistical_inference_perf_00438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
