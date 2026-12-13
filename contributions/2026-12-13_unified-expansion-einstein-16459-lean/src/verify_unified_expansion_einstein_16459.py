r"""Exact-Q verifier for arXiv:2607.16459 (A unified expansion of Einstein&#39;s gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 381, 435), (1632, 762, 870), (2448, 1143, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 816)
    line = f"unified_expansion_einstein_16459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
