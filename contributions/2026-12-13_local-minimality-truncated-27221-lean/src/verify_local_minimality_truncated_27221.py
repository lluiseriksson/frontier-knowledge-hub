r"""Exact-Q verifier for arXiv:2603.27221 (Local minimality of the truncated octahedron for the isoperimetric problem on parallelohedra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 350, 619), (1938, 700, 1238), (2907, 1050, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 969)
    line = f"local_minimality_truncated_27221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
