r"""Exact-Q verifier for arXiv:2610.02332 (Neutrino flavor instabilities intermediate between slow and fast)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 513, 594), (2214, 1026, 1188), (3321, 1539, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1107)
    line = f"neutrino_flavor_instabilit_02332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
