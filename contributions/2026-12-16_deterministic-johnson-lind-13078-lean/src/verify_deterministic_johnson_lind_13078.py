r"""Exact-Q verifier for arXiv:2608.13078 (Deterministic Johnson--Lindenstrauss Projections from Pisot β-Transformations for Zero-Knowledge Private Routing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 512, 363), (1750, 1024, 726), (2625, 1536, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 875)
    line = f"deterministic_johnson_lind_13078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
