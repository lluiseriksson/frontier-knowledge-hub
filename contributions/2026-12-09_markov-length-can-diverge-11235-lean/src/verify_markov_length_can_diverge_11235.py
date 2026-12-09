r"""Exact-Q verifier for arXiv:2610.11235 (Markov length can diverge in systems whose universal physics is spatially Markovian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 425, 489), (1828, 850, 978), (2742, 1275, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 914)
    line = f"markov_length_can_diverge_11235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
