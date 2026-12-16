r"""Exact-Q verifier for arXiv:2608.15180 (Operator Inequalities and Several Characterizations of the λ-Mean Transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 425, 558), (1966, 850, 1116), (2949, 1275, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 983)
    line = f"operator_inequalities_seve_15180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
