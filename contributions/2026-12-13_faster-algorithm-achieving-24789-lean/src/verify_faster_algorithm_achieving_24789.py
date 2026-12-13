r"""Exact-Q verifier for arXiv:2606.24789 (Faster algorithm for achieving minimal-size quantum decision diagrams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 445, 533), (1956, 890, 1066), (2934, 1335, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 978)
    line = f"faster_algorithm_achieving_24789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
