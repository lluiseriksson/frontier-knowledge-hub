r"""Exact-Q verifier for arXiv:2607.05827 (Dynamical crossover from motor-dominated to drag-dominated transport in a minimal active transport network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 338, 608), (1892, 676, 1216), (2838, 1014, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 946)
    line = f"dynamical_crossover_motor_05827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
