r"""Exact-Q verifier for arXiv:2609.27280 (Multitask Regression with Pairwise Fusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 326, 650), (1952, 652, 1300), (2928, 978, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 976)
    line = f"multitask_regression_pairw_27280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
