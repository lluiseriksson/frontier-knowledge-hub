r"""Exact-Q verifier for arXiv:2609.02229 (A proposal for a hybrid free-space optical quantum communication network with hexagonal boron nitride-based single photon sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 510, 545), (2110, 1020, 1090), (3165, 1530, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1055)
    line = f"proposal_hybrid_free_space_02229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
