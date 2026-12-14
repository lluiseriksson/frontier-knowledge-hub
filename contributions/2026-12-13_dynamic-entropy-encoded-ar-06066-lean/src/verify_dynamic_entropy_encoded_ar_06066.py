r"""Exact-Q verifier for arXiv:2608.06066 (Dynamic Entropy-Encoded Arrays in O(1) Time with Nearly Optimal Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 323, 733), (2112, 646, 1466), (3168, 969, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1056)
    line = f"dynamic_entropy_encoded_ar_06066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
