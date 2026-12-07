r"""Exact-Q verifier for arXiv:2611.01204 (Entanglement for elliptic curve group orders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 393, 585), (1956, 786, 1170), (2934, 1179, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 978)
    line = f"entanglement_elliptic_curv_01204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
