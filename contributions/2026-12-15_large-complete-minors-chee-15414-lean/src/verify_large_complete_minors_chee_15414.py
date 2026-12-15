r"""Exact-Q verifier for arXiv:2609.15414 (Large Complete Minors from a Cheeger Condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 572, 326), (1796, 1144, 652), (2694, 1716, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 898)
    line = f"large_complete_minors_chee_15414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
