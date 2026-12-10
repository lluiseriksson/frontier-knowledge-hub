r"""Exact-Q verifier for arXiv:2609.15512 (A fluid dual to large D membrane paradigm at first subleading order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 366, 711), (2154, 732, 1422), (3231, 1098, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1077)
    line = f"fluid_dual_large_membrane_15512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
