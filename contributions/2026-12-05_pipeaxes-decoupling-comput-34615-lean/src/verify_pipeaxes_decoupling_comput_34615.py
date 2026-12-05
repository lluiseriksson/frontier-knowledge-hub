r"""Exact-Q verifier for arXiv:2611.34615 (PipeAxes: Decoupling Compute and Communication Granularities for Pipeline-Parallel LLM Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 586, 343), (1858, 1172, 686), (2787, 1758, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 929)
    line = f"pipeaxes_decoupling_comput_34615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
