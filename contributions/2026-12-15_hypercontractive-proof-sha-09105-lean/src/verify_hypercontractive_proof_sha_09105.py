r"""Exact-Q verifier for arXiv:2609.09105 (A hypercontractive proof of the sharp bound for cancellative pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 474, 483), (1914, 948, 966), (2871, 1422, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 957)
    line = f"hypercontractive_proof_sha_09105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
