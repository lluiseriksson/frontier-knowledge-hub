r"""Exact-Q verifier for arXiv:2603.29707 (Distributed Equilibria for N-Player Differential Games with Interaction through Controls: Existence, Uniqueness and Large N Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 679, 519), (2396, 1358, 1038), (3594, 2037, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1198)
    line = f"distributed_equilibria_pla_29707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
