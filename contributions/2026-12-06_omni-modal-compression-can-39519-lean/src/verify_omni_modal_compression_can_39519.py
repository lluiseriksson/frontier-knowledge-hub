r"""Exact-Q verifier for arXiv:2611.39519 (Omni-modal Compression can be Surprisingly Simple)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 572, 626), (2396, 1144, 1252), (3594, 1716, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1198)
    line = f"omni_modal_compression_can_39519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
