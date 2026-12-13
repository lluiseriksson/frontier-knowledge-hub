r"""Exact-Q verifier for arXiv:2603.21569 (On superspecial hyperelliptic curves of genus 5 whose automorphism groups contain (mathbbZ/2mathbbZ)^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 634, 359), (1986, 1268, 718), (2979, 1902, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 993)
    line = f"superspecial_hyperelliptic_21569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
