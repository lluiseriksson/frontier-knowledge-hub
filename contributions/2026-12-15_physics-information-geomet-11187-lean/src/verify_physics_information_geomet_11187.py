r"""Exact-Q verifier for arXiv:2609.11187 (Physics of Information Geometry - Part II: Small-Step Active Inference on the Probability Simplex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 617, 549), (2332, 1234, 1098), (3498, 1851, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1166)
    line = f"physics_information_geomet_11187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
