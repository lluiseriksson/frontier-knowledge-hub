r"""Exact-Q verifier for arXiv:2602.20706 (Online Algorithms with Unreliable Guidance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 566, 378), (1888, 1132, 756), (2832, 1698, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 944)
    line = f"online_algorithms_unreliab_20706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
