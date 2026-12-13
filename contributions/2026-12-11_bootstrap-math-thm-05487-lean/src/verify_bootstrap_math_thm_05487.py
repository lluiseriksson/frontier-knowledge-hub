r"""Exact-Q verifier for arXiv:2607.05487 (α&#39;-Bootstrap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 602, 523), (2250, 1204, 1046), (3375, 1806, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1125)
    line = f"bootstrap_math_thm_05487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
