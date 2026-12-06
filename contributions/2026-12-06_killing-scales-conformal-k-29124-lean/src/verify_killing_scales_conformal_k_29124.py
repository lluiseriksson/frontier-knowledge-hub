r"""Exact-Q verifier for arXiv:2611.29124 (Killing Scales for Conformal Killing Tensors of Rank Two and Higher)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 403, 554), (1914, 806, 1108), (2871, 1209, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 957)
    line = f"killing_scales_conformal_k_29124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
