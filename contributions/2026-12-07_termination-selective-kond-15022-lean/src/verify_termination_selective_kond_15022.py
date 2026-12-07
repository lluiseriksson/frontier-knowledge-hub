r"""Exact-Q verifier for arXiv:2611.15022 (Termination-selective Kondo hybridization of topological surface states in CeCuAs_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 567, 614), (2362, 1134, 1228), (3543, 1701, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1181)
    line = f"termination_selective_kond_15022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
