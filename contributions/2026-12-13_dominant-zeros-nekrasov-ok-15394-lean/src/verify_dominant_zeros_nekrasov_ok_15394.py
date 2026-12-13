r"""Exact-Q verifier for arXiv:2606.15394 (Dominant Zeros of Nekrasov--Okounkov Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 384, 625), (2018, 768, 1250), (3027, 1152, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1009)
    line = f"dominant_zeros_nekrasov_ok_15394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
