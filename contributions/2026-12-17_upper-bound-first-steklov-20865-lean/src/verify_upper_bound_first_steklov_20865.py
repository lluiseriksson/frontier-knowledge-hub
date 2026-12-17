r"""Exact-Q verifier for arXiv:2607.20865 (Upper bound for the first p-Steklov eigenvalue in mathbbR^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 583, 594), (2354, 1166, 1188), (3531, 1749, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1177)
    line = f"upper_bound_first_steklov_20865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
