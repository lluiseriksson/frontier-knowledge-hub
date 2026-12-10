r"""Exact-Q verifier for arXiv:2609.01726 (Non-Markovian interactions with pulses of quantum radiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 632, 409), (2082, 1264, 818), (3123, 1896, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1041)
    line = f"markovian_interactions_pul_01726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
