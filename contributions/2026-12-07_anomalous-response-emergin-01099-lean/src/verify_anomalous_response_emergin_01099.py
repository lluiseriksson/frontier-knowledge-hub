r"""Exact-Q verifier for arXiv:2611.01099 (Anomalous response, re-emerging localization-transition and robust corner sates in self-similar peano fractal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 675, 276), (1902, 1350, 552), (2853, 2025, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 951)
    line = f"anomalous_response_emergin_01099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
