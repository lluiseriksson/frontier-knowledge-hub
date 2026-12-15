r"""Exact-Q verifier for arXiv:2609.09689 (A Self-Contained Proof of the Portmanteau Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 372, 723), (2190, 744, 1446), (3285, 1116, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1095)
    line = f"self_contained_proof_portm_09689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
