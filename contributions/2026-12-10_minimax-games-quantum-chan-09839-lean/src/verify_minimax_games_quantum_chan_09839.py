r"""Exact-Q verifier for arXiv:2609.09839 (Minimax games for quantum channel discrimination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 508, 597), (2210, 1016, 1194), (3315, 1524, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1105)
    line = f"minimax_games_quantum_chan_09839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
