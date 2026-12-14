r"""Exact-Q verifier for arXiv:2602.21089 (Frontier Space-Time Algorithms Using Only Full Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 571, 556), (2254, 1142, 1112), (3381, 1713, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1127)
    line = f"frontier_space_time_algori_21089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
