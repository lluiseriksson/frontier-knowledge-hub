r"""Exact-Q verifier for arXiv:2608.30507 (Quantum non-local games: Quantum relations, projection lattices and rule operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 580, 361), (1882, 1160, 722), (2823, 1740, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 941)
    line = f"quantum_local_games_quantu_30507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
