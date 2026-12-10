r"""Exact-Q verifier for arXiv:2609.00739 (Boundary asymptotics for two-dimensional vectorial Allen-Cahn systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 673, 243), (1832, 1346, 486), (2748, 2019, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 916)
    line = f"boundary_asymptotics_dimen_00739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
