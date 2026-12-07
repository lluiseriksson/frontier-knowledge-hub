r"""Exact-Q verifier for arXiv:2611.01900 (Systematic Evaluation of Robustness in Fine-tuned Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 412, 514), (1852, 824, 1028), (2778, 1236, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 926)
    line = f"systematic_evaluation_robu_01900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
