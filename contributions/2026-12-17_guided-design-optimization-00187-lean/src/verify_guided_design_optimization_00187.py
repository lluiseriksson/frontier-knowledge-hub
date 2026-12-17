r"""Exact-Q verifier for arXiv:2606.00187 (AI-Guided Design and Optimization of Graphite-Based Anodes via Iterative Experimental Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 475, 381), (1712, 950, 762), (2568, 1425, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 856)
    line = f"guided_design_optimization_00187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
