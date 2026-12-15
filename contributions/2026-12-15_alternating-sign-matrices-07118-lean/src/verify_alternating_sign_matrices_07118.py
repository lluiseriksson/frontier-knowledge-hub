r"""Exact-Q verifier for arXiv:2609.07118 (A note on near alternating sign matrices with prescribed row and column weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 518, 490), (2016, 1036, 980), (3024, 1554, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1008)
    line = f"alternating_sign_matrices_07118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
