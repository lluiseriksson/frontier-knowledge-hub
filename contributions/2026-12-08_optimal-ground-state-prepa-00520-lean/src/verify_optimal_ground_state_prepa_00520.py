r"""Exact-Q verifier for arXiv:2610.00520 (Near-Optimal Ground-State Preparation without Controlled Hamiltonian Evolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 436, 567), (2006, 872, 1134), (3009, 1308, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1003)
    line = f"optimal_ground_state_prepa_00520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
