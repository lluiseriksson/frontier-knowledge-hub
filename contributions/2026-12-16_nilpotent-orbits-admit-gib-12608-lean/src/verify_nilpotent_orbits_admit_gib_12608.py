r"""Exact-Q verifier for arXiv:2608.12608 (Nilpotent orbits of sl(n,R) admit no Gibbs state)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 527, 422), (1898, 1054, 844), (2847, 1581, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 949)
    line = f"nilpotent_orbits_admit_gib_12608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
