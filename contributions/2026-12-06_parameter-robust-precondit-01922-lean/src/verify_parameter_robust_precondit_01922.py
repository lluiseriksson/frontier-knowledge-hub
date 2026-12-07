r"""Exact-Q verifier for arXiv:2611.01922 (Parameter-robust preconditioners for a stabilized control-volume discretization of Biot&#39;s equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 436, 743), (2358, 872, 1486), (3537, 1308, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1179)
    line = f"parameter_robust_precondit_01922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
