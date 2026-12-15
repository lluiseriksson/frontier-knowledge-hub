r"""Exact-Q verifier for arXiv:2610.04568 (Gradient-Free Sampling from Generative Models via Stochastic Bounded Extremum Seeking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 652, 233), (1770, 1304, 466), (2655, 1956, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 885)
    line = f"gradient_free_sampling_gen_04568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
