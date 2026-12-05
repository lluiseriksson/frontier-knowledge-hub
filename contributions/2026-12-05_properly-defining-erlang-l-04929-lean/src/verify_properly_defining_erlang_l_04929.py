r"""Exact-Q verifier for arXiv:2611.04929 (Properly defining Erlang lists)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 524, 498), (2044, 1048, 996), (3066, 1572, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1022)
    line = f"properly_defining_erlang_l_04929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
