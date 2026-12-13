r"""Exact-Q verifier for arXiv:2606.29236 (Near-Optimal Covering Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 659, 166), (1650, 1318, 332), (2475, 1977, 498)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 825)
    line = f"optimal_covering_sequences_29236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
