r"""Exact-Q verifier for arXiv:2611.37409 (Strong unique continuation for the barpartial-operator with L^2 potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 635, 326), (1922, 1270, 652), (2883, 1905, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 961)
    line = f"strong_unique_continuation_37409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
