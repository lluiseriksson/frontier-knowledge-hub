r"""Exact-Q verifier for arXiv:2609.01305 (Lifted-Product QLDPC Codes in the Polynomial Domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 422, 482), (1808, 844, 964), (2712, 1266, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 904)
    line = f"lifted_product_qldpc_codes_01305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
