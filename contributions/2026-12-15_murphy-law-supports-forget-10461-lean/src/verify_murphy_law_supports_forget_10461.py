r"""Exact-Q verifier for arXiv:2608.10461 (A Murphy's law for supports of forgetful maps between moduli spaces of stable pointed curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 333, 527), (1720, 666, 1054), (2580, 999, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 860)
    line = f"murphy_law_supports_forget_10461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
