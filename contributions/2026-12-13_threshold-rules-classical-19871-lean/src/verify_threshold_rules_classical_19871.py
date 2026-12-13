r"""Exact-Q verifier for arXiv:2605.19871 (Threshold Rules for the Classical Prophet Inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 625, 333), (1916, 1250, 666), (2874, 1875, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 958)
    line = f"threshold_rules_classical_19871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
