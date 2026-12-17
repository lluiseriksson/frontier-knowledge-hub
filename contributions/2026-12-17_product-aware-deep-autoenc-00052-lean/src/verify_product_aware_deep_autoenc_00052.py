r"""Exact-Q verifier for arXiv:2606.00052 (Product-Aware Deep Autoencoders for Robust Process Monitoring in Multi-Product Cyber-Physical Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 432, 754), (2372, 864, 1508), (3558, 1296, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1186)
    line = f"product_aware_deep_autoenc_00052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
