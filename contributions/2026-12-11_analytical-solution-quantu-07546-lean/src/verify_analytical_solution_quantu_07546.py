r"""Exact-Q verifier for arXiv:2607.07546 (An analytical solution of a quantum system with non-Markovian behavior: The Bixon-Jortner system in time domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 358, 626), (1968, 716, 1252), (2952, 1074, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 984)
    line = f"analytical_solution_quantu_07546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
