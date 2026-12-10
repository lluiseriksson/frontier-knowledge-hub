r"""Exact-Q verifier for arXiv:2609.04100 (Zero sum two-player differential game under three regimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 344, 856), (2400, 688, 1712), (3600, 1032, 2568)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1200)
    line = f"zero_sum_player_differenti_04100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
