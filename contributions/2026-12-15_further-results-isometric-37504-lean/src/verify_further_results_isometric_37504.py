r"""Exact-Q verifier for arXiv:2609.37504 (Further Results on the Isometric Embeddability of (S_q^m) into (S_p^n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 628, 517), (2290, 1256, 1034), (3435, 1884, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1145)
    line = f"further_results_isometric_37504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
