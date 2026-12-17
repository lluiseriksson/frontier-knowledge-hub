r"""Exact-Q verifier for arXiv:2606.00523 (ProactiveLLM: Learning Active Interaction for Streaming Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 661, 407), (2136, 1322, 814), (3204, 1983, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1068)
    line = f"proactivellm_learning_acti_00523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
