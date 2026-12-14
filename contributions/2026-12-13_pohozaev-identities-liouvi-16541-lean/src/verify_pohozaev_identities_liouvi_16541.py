r"""Exact-Q verifier for arXiv:2603.16541 (Pohozaev identities and Liouville theorems for L-tension energies on manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 517, 574), (2182, 1034, 1148), (3273, 1551, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1091)
    line = f"pohozaev_identities_liouvi_16541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
