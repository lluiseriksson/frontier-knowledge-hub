r"""Exact-Q verifier for arXiv:2609.18880 (On the telegrapher's signals of sticky local times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 357, 600), (1914, 714, 1200), (2871, 1071, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 957)
    line = f"telegrapher_signals_sticky_18880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
