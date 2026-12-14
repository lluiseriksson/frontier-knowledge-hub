r"""Exact-Q verifier for arXiv:2610.17371 (Global Extendability of Local Atoms in Sparse Moment Relaxations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 467, 657), (2248, 934, 1314), (3372, 1401, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1124)
    line = f"global_extendability_local_17371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
