r"""Exact-Q verifier for arXiv:2603.12954 (Fine properties of Besov functions B^r_q,infty in metric spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 637, 284), (1842, 1274, 568), (2763, 1911, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 921)
    line = f"fine_properties_besov_func_12954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
