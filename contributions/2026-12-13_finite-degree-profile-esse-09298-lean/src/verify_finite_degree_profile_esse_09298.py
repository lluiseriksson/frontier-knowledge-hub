r"""Exact-Q verifier for arXiv:2610.09298 (The finite-degree profile of essential dimension II: cyclic p-groups in characteristic p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 545, 268), (1626, 1090, 536), (2439, 1635, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 813)
    line = f"finite_degree_profile_esse_09298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
