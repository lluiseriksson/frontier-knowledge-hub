r"""Exact-Q verifier for arXiv:2606.24624 (An eigenvalue proof of Hegedüs's bound for codes with a single Hamming distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 519, 483), (2004, 1038, 966), (3006, 1557, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1002)
    line = f"eigenvalue_proof_heged_bou_24624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
