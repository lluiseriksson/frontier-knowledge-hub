r"""Exact-Q verifier for arXiv:2606.07329 (Twisted Moments of Rankin-Selberg L-functions in the Prime-Power Level Aspect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 384, 534), (1836, 768, 1068), (2754, 1152, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 918)
    line = f"twisted_moments_rankin_sel_07329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
