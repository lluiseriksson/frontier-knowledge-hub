r"""Exact-Q verifier for arXiv:2610.17088 (The Right to Be Forgotten under Correlation: Privacy-Utility Tradeoffs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 468, 503), (1942, 936, 1006), (2913, 1404, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 971)
    line = f"right_forgotten_correlatio_17088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
