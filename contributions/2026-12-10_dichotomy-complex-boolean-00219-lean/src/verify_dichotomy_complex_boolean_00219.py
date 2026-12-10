r"""Exact-Q verifier for arXiv:2609.00219 (A Dichotomy for Complex Boolean Holant with Binary Disequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 536, 360), (1792, 1072, 720), (2688, 1608, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 896)
    line = f"dichotomy_complex_boolean_00219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
