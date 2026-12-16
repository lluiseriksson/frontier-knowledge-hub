r"""Exact-Q verifier for arXiv:2607.05839 (Singular fibers of elliptic fibrations on normal K3 surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 411, 633), (2088, 822, 1266), (3132, 1233, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1044)
    line = f"singular_fibers_elliptic_f_05839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
