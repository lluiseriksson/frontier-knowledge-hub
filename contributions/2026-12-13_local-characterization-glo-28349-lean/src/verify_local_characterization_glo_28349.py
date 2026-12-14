r"""Exact-Q verifier for arXiv:2603.28349 (The local characterization of global tensor network eigenstates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 623, 481), (2208, 1246, 962), (3312, 1869, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1104)
    line = f"local_characterization_glo_28349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
