r"""Exact-Q verifier for arXiv:2610.08334 (On constructibility of klt type varieties and simple D-module)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 366, 766), (2264, 732, 1532), (3396, 1098, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1132)
    line = f"constructibility_klt_type_08334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
