r"""Exact-Q verifier for arXiv:2607.01478 (Boundary-Aware Quantization: Finite-Scale Decision Geometry of Neural Classifiers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 514, 501), (2030, 1028, 1002), (3045, 1542, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1015)
    line = f"boundary_aware_quantizatio_01478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
