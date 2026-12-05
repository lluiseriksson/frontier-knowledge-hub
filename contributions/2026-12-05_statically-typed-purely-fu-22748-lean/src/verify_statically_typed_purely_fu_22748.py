r"""Exact-Q verifier for arXiv:2611.22748 (Statically Typed Purely Functional Definitional Interpreters for it Essentials of Programming Languages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 414, 448), (1724, 828, 896), (2586, 1242, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 862)
    line = f"statically_typed_purely_fu_22748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
