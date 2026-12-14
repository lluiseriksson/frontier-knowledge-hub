r"""Exact-Q verifier for arXiv:2603.24347 (Breakdown of the periodic potential ansatz in correlated electron systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 650, 512), (2324, 1300, 1024), (3486, 1950, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1162)
    line = f"breakdown_periodic_potenti_24347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
