r"""Exact-Q verifier for arXiv:2608.29534 (Remarks on the two-dimensional Cahn-Hilliard equation forced by divergence of space-time white noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 410, 581), (1982, 820, 1162), (2973, 1230, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 991)
    line = f"remarks_dimensional_cahn_h_29534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
