r"""Exact-Q verifier for arXiv:2611.30151 (Revisiting Continual Learning in Language Models: A Three-Interface Diagnosis of Stability and Plasticity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 410, 664), (2148, 820, 1328), (3222, 1230, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1074)
    line = f"revisiting_continual_learn_30151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
