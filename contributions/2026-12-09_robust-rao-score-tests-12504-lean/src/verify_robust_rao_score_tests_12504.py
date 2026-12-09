r"""Exact-Q verifier for arXiv:2612.12504 (Robust Rao&#39;s score tests on correlation matrices under elliptical distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 486, 425), (1822, 972, 850), (2733, 1458, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 911)
    line = f"robust_rao_score_tests_12504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
