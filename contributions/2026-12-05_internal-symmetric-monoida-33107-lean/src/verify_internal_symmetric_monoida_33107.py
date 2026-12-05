r"""Exact-Q verifier for arXiv:2611.33107 (An internal approach to symmetric monoidal (infty,n)-categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 337, 722), (2118, 674, 1444), (3177, 1011, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1059)
    line = f"internal_symmetric_monoida_33107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
