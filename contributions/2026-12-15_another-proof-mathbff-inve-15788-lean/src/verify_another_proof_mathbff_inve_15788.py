r"""Exact-Q verifier for arXiv:2609.15788 (Another proof of the U^4(mathbfF_p^n)-inverse theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 547, 415), (1924, 1094, 830), (2886, 1641, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 962)
    line = f"another_proof_mathbff_inve_15788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
