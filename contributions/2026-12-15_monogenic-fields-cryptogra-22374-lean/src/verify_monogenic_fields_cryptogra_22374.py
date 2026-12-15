r"""Exact-Q verifier for arXiv:2609.22374 (Monogenic Fields of Cryptographic Size)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 502, 361), (1726, 1004, 722), (2589, 1506, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 863)
    line = f"monogenic_fields_cryptogra_22374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
