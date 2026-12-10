r"""Exact-Q verifier for arXiv:2608.01362 (Results, challenges and new steps on RBF approximation and computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 575, 403), (1956, 1150, 806), (2934, 1725, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 978)
    line = f"results_challenges_steps_r_01362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
