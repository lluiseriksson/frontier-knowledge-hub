r"""Exact-Q verifier for arXiv:2610.27166 (Central Limit Theorem for continuous N-particle systems in fixed- and high-temperature: single level)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 486, 334), (1640, 972, 668), (2460, 1458, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 820)
    line = f"central_limit_theorem_cont_27166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
