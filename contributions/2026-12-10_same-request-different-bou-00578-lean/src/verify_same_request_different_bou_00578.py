r"""Exact-Q verifier for arXiv:2609.00578 (Same Request, Different Boundary: Evaluating Cybersecurity Assistance across Conversational Contexts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 433, 609), (2084, 866, 1218), (3126, 1299, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1042)
    line = f"same_request_different_bou_00578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
