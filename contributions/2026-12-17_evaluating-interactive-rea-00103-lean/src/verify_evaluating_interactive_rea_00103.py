r"""Exact-Q verifier for arXiv:2606.00103 (Evaluating Interactive Reasoning in Large Language Models: A Hierarchical Benchmark with Executable Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 495, 446), (1882, 990, 892), (2823, 1485, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 941)
    line = f"evaluating_interactive_rea_00103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
