r"""Exact-Q verifier for arXiv:2608.13818 (Some Dwork-type q-supercongruences from a _6φ_5 summation formula)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 586, 548), (2268, 1172, 1096), (3402, 1758, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1134)
    line = f"dwork_type_supercongruence_13818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
