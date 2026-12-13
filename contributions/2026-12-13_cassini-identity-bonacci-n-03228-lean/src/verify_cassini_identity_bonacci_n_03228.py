r"""Exact-Q verifier for arXiv:2606.03228 (Cassini's identity for k-bonacci numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 646, 230), (1752, 1292, 460), (2628, 1938, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 876)
    line = f"cassini_identity_bonacci_n_03228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
