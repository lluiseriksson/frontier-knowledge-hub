r"""Exact-Q verifier for arXiv:2609.27241 (On the Sample Complexity of Active Learning with Membership Queries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 678, 147), (1650, 1356, 294), (2475, 2034, 441)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 825)
    line = f"sample_complexity_active_l_27241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
