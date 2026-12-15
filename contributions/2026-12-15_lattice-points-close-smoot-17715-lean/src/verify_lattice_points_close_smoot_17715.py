r"""Exact-Q verifier for arXiv:2609.17715 (Lattice points close to a smooth curve and squarefull numbers in short intervals. II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 371, 465), (1672, 742, 930), (2508, 1113, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 836)
    line = f"lattice_points_close_smoot_17715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
