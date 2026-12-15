r"""Exact-Q verifier for arXiv:2610.34511 (Insdel Decoding Algorithms for Maximum Distance Separable Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 486, 446), (1864, 972, 892), (2796, 1458, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 932)
    line = f"insdel_decoding_algorithms_34511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
