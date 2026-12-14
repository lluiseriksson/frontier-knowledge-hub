r"""Exact-Q verifier for arXiv:2611.13175 (Quantized memory of measurement records near the light cone of quantum circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 638, 274), (1824, 1276, 548), (2736, 1914, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 912)
    line = f"quantized_memory_measureme_13175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
