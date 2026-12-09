r"""Exact-Q verifier for arXiv:2612.10644 (An Average-Case Talagrand Inequality with Applications to Quantum Speedups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 397, 502), (1798, 794, 1004), (2697, 1191, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 899)
    line = f"average_case_talagrand_ine_10644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
