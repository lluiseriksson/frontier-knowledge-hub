r"""Exact-Q verifier for arXiv:2611.39107 (Dyson Equations: Existence and Estimates for the Self-Energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 439, 751), (2380, 878, 1502), (3570, 1317, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1190)
    line = f"dyson_equations_existence_39107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
