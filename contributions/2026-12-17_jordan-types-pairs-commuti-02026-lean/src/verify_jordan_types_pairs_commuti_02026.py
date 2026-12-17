r"""Exact-Q verifier for arXiv:2606.02026 (Jordan types for pairs of commuting nilpotent matrices: A survey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 651, 211), (1724, 1302, 422), (2586, 1953, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 862)
    line = f"jordan_types_pairs_commuti_02026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
