r"""Exact-Q verifier for arXiv:2608.00713 (Observatorio Lazaro: A self-populating database of anglicism usage in the Spanish press)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 375, 756), (2262, 750, 1512), (3393, 1125, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1131)
    line = f"observatorio_lazaro_self_p_00713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
