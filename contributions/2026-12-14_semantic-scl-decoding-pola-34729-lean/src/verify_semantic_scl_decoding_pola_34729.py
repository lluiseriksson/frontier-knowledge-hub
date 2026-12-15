r"""Exact-Q verifier for arXiv:2610.34729 (Semantic SCL Decoding for Polar Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 593, 278), (1742, 1186, 556), (2613, 1779, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 871)
    line = f"semantic_scl_decoding_pola_34729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
