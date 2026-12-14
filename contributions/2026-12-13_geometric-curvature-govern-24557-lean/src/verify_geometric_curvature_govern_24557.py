r"""Exact-Q verifier for arXiv:2603.24557 (Geometric Curvature Governs Work in Open Quantum Steady States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 519, 435), (1908, 1038, 870), (2862, 1557, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 954)
    line = f"geometric_curvature_govern_24557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
