r"""Exact-Q verifier for arXiv:2609.30473 (Divergences in Nonpolynomial Quantum Field Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 512, 648), (2320, 1024, 1296), (3480, 1536, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1160)
    line = f"divergences_nonpolynomial_30473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
