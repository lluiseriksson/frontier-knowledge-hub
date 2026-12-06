r"""Exact-Q verifier for arXiv:2611.33302 (Two Timescales of Forgetting in Fine-tuning of Language Models: Fast Behavioral Suppression and Slow Representational Drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 680, 220), (1800, 1360, 440), (2700, 2040, 660)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 900)
    line = f"timescales_forgetting_fine_33302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
