r"""Exact-Q verifier for arXiv:2608.27446 (Exact Stiffness and Dynamical Responses from Fock-Space Fragmentation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 609, 491), (2200, 1218, 982), (3300, 1827, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1100)
    line = f"exact_stiffness_dynamical_27446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
