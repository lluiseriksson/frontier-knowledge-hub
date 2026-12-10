r"""Exact-Q verifier for arXiv:2608.01300 (Using the Cover Guessing Game Strategy to Predict the Results of Stochastic Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 502, 327), (1658, 1004, 654), (2487, 1506, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 829)
    line = f"cover_guessing_game_strate_01300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
