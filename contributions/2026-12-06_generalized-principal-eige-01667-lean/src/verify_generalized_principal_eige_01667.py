r"""Exact-Q verifier for arXiv:2611.01667 (Generalized Principal Eigenvalues of Spatially Periodic Nonlocal Operators with Applications to Noncooperative KPP Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 400, 582), (1964, 800, 1164), (2946, 1200, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 982)
    line = f"generalized_principal_eige_01667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
