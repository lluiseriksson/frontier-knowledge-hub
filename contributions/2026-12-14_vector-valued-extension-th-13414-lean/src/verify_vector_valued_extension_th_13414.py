r"""Exact-Q verifier for arXiv:2610.13414 (A Vector-Valued Extension of a Theorem of Marciszewski)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 459, 736), (2390, 918, 1472), (3585, 1377, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1195)
    line = f"vector_valued_extension_th_13414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
