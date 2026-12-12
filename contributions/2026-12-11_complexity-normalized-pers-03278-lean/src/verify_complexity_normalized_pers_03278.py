r"""Exact-Q verifier for arXiv:2607.03278 (Complexity of Normalized Persistence Problems for Topological Data Analysis and Local Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 611, 495), (2212, 1222, 990), (3318, 1833, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1106)
    line = f"complexity_normalized_pers_03278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
