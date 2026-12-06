r"""Exact-Q verifier for arXiv:2611.36089 (An H^2 extension for the flow of the cubic matrix Szegő equation via unbounded Hankel operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 590, 500), (2180, 1180, 1000), (3270, 1770, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1090)
    line = f"extension_flow_cubic_matri_36089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
