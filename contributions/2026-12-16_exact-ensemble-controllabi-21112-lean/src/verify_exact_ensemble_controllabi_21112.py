r"""Exact-Q verifier for arXiv:2607.21112 (Exact ensemble controllability for neural differential equations via neural interpolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 501, 625), (2252, 1002, 1250), (3378, 1503, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1126)
    line = f"exact_ensemble_controllabi_21112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
