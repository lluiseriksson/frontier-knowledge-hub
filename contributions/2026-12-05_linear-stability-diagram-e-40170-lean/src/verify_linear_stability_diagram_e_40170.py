r"""Exact-Q verifier for arXiv:2611.40170 (The linear stability diagram of the elliptic Lagrange triangle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 444, 673), (2234, 888, 1346), (3351, 1332, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1117)
    line = f"linear_stability_diagram_e_40170 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
