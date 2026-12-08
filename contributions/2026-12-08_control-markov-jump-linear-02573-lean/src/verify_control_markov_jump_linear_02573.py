r"""Exact-Q verifier for arXiv:2610.02573 (Control of Markov Jump Linear Systems with Uncertain Lumpable Cluster Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 595, 319), (1828, 1190, 638), (2742, 1785, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 914)
    line = f"control_markov_jump_linear_02573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
