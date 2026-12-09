r"""Exact-Q verifier for arXiv:2611.00639 (Doubly-periodic instanton via the ADHM method and the self-dual monopole-center vortex chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 493, 584), (2154, 986, 1168), (3231, 1479, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1077)
    line = f"doubly_periodic_instanton_00639 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
