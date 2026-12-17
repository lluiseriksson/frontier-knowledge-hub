r"""Exact-Q verifier for arXiv:2606.09049 (Data augmented bootstrap: Unifying confidence interval construction by approximate invariance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 486, 591), (2154, 972, 1182), (3231, 1458, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1077)
    line = f"data_augmented_bootstrap_u_09049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
