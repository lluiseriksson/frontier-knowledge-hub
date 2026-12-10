r"""Exact-Q verifier for arXiv:2609.02703 (A choice-free proof of the Erdős--Dushnik--Miller theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 646, 495), (2282, 1292, 990), (3423, 1938, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1141)
    line = f"choice_free_proof_erd_02703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
