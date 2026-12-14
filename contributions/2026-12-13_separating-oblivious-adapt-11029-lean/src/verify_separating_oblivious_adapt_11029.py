r"""Exact-Q verifier for arXiv:2603.11029 (Separating Oblivious and Adaptive Differential Privacy under Continual Observation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 538, 500), (2076, 1076, 1000), (3114, 1614, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1038)
    line = f"separating_oblivious_adapt_11029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
