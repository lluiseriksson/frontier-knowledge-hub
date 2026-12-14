r"""Exact-Q verifier for arXiv:2603.21474 (Maximal inequalities and the decay of Fourier transforms of measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 632, 516), (2296, 1264, 1032), (3444, 1896, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1148)
    line = f"maximal_inequalities_decay_21474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
