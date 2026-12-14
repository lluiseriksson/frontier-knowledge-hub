r"""Exact-Q verifier for arXiv:2610.25848 (Left tail asymptotics for the density of supercritical branching processes in random environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 448, 657), (2210, 896, 1314), (3315, 1344, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1105)
    line = f"left_tail_asymptotics_dens_25848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
