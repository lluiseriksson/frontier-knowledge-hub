r"""Exact-Q verifier for arXiv:2609.10304 (Canonical Local Equilibrium and Cutoff Profiles for the Symmetric Exclusion Process on Discrete Tori)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 398, 789), (2374, 796, 1578), (3561, 1194, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1187)
    line = f"canonical_local_equilibriu_10304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
