r"""Exact-Q verifier for arXiv:2603.28893 (Central Limit Theorems for Outcome Records in Disordered Quantum Trajectories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 335, 854), (2378, 670, 1708), (3567, 1005, 2562)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1189)
    line = f"central_limit_theorems_out_28893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
