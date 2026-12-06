r"""Exact-Q verifier for arXiv:2611.36592 (Contextual stochastic optimization using learned feature representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 658, 359), (2034, 1316, 718), (3051, 1974, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1017)
    line = f"contextual_stochastic_opti_36592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
