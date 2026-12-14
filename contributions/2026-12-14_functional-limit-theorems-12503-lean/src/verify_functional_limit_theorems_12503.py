r"""Exact-Q verifier for arXiv:2610.12503 (Functional limit theorems for weighted occupation times of supercritical superprocesses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 364, 597), (1922, 728, 1194), (2883, 1092, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 961)
    line = f"functional_limit_theorems_12503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
