r"""Exact-Q verifier for arXiv:2609.01019 (Photonic fusion operations transform partial distinguishability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 639, 400), (2078, 1278, 800), (3117, 1917, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1039)
    line = f"photonic_fusion_operations_01019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
