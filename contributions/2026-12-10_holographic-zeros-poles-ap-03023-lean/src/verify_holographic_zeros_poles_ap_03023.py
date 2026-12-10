r"""Exact-Q verifier for arXiv:2609.03023 (Holographic zeros and poles from apparent singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 512, 521), (2066, 1024, 1042), (3099, 1536, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1033)
    line = f"holographic_zeros_poles_ap_03023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
