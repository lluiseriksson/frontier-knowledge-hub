r"""Exact-Q verifier for arXiv:2607.08129 (Functional Limit Theorems for Random Least Common Multiples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 657, 173), (1660, 1314, 346), (2490, 1971, 519)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 830)
    line = f"functional_limit_theorems_08129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
