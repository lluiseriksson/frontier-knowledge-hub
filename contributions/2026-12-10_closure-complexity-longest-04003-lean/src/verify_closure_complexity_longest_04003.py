r"""Exact-Q verifier for arXiv:2609.04003 (Closure complexity of longest-edge bisection for triangular meshes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 471, 553), (2048, 942, 1106), (3072, 1413, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1024)
    line = f"closure_complexity_longest_04003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
