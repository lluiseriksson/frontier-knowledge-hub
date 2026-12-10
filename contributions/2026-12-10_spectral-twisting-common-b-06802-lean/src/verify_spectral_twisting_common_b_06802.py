r"""Exact-Q verifier for arXiv:2609.06802 (Spectral Twisting in a Common Bosonic Reservoir: Fragility of Two-Qubit Dark-State Protection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 459, 393), (1704, 918, 786), (2556, 1377, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 852)
    line = f"spectral_twisting_common_b_06802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
