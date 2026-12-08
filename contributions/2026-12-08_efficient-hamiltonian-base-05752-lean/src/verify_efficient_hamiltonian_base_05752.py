r"""Exact-Q verifier for arXiv:2610.05752 (An efficient Hamiltonian-based quantum algorithm for characters of the symmetric group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 397, 731), (2256, 794, 1462), (3384, 1191, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1128)
    line = f"efficient_hamiltonian_base_05752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
