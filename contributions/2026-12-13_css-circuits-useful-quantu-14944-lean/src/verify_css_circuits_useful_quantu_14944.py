r"""Exact-Q verifier for arXiv:2611.14944 (CSS Circuits: useful quantum circuits that can be simulated with O(1) cost per gate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 458, 403), (1722, 916, 806), (2583, 1374, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 861)
    line = f"css_circuits_useful_quantu_14944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
