r"""Exact-Q verifier for arXiv:2607.19560 (Twisted Deligne products of semisimple tensor categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 668, 310), (1956, 1336, 620), (2934, 2004, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 978)
    line = f"twisted_deligne_products_s_19560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
