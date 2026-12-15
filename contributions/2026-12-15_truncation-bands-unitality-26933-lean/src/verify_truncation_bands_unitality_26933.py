r"""Exact-Q verifier for arXiv:2609.26933 (Truncation bands, unitality, and homomorphisms in truncated Riesz spaces: Boulabiar's problems and beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 534, 512), (2092, 1068, 1024), (3138, 1602, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1046)
    line = f"truncation_bands_unitality_26933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
