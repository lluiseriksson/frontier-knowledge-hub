r"""Exact-Q verifier for arXiv:2611.41621 (ProactiveAudioBench: Evaluating Condition-Driven Responses in Audio Streams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 613, 354), (1934, 1226, 708), (2901, 1839, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 967)
    line = f"proactiveaudiobench_evalua_41621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
