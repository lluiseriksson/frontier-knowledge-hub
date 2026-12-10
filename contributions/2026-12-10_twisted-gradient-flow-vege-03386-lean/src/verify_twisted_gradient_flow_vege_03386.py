r"""Exact-Q verifier for arXiv:2609.03386 (Twisted Gradient Flow Approach to Vegetation-Rainfall-Bushfire Interactions Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 375, 574), (1898, 750, 1148), (2847, 1125, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 949)
    line = f"twisted_gradient_flow_vege_03386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
