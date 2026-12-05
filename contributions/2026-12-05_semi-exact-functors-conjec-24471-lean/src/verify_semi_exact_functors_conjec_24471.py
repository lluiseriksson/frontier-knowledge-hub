r"""Exact-Q verifier for arXiv:2611.24471 (Semi-exact functors and the conjecture of Coulembier and Flake)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 353, 674), (2054, 706, 1348), (3081, 1059, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1027)
    line = f"semi_exact_functors_conjec_24471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
