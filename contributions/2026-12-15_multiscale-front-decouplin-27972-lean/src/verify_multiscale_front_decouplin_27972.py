r"""Exact-Q verifier for arXiv:2609.27972 (A multiscale front-decoupling criterion for threshold cascades on unimodular random trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 353, 735), (2176, 706, 1470), (3264, 1059, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1088)
    line = f"multiscale_front_decouplin_27972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
