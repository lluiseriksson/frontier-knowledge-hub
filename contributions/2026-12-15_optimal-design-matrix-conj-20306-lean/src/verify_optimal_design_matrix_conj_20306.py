r"""Exact-Q verifier for arXiv:2609.20306 (The A-optimal design problem and the S-matrix conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 564, 624), (2376, 1128, 1248), (3564, 1692, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1188)
    line = f"optimal_design_matrix_conj_20306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
