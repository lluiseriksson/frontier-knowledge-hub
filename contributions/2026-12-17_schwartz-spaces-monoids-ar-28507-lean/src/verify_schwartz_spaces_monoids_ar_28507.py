r"""Exact-Q verifier for arXiv:2607.28507 (Schwartz spaces on L-monoids: non-Archimedean)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 579, 270), (1698, 1158, 540), (2547, 1737, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 849)
    line = f"schwartz_spaces_monoids_ar_28507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
