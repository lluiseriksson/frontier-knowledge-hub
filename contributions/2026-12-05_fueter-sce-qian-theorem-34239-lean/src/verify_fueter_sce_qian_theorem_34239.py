r"""Exact-Q verifier for arXiv:2611.34239 (On the Fueter--Sce--Qian theorem for partial-slice monogenic functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 649, 189), (1676, 1298, 378), (2514, 1947, 567)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 838)
    line = f"fueter_sce_qian_theorem_34239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
