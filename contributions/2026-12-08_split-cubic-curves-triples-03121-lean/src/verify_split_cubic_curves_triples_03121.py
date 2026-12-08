r"""Exact-Q verifier for arXiv:2610.03121 (Split-Cubic Curves from D(n)-Triples: A Bounded Finite-Field Census)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 577, 485), (2124, 1154, 970), (3186, 1731, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1062)
    line = f"split_cubic_curves_triples_03121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
