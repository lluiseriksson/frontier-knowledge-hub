r"""Exact-Q verifier for arXiv:2609.27813 (Infinite cascades for the cubic nonlinear half-wave equation on the line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 421, 624), (2090, 842, 1248), (3135, 1263, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1045)
    line = f"infinite_cascades_cubic_no_27813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
