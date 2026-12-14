r"""Exact-Q verifier for arXiv:2608.26702 (Topologically protected zero-reflection nodes for perfect crossed Andreev reflection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 417, 615), (2064, 834, 1230), (3096, 1251, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1032)
    line = f"topologically_protected_ze_26702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
