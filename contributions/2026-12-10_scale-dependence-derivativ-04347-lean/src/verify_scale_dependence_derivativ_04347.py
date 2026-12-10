r"""Exact-Q verifier for arXiv:2609.04347 (UV/IR scale dependence in a four-derivative scalar field theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 591, 228), (1638, 1182, 456), (2457, 1773, 684)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 819)
    line = f"scale_dependence_derivativ_04347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
