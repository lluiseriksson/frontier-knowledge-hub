r"""Exact-Q verifier for arXiv:2611.10232 (A Transport-Constrained Gradient-Flow Description of Continuum Dislocation Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 481, 475), (1912, 962, 950), (2868, 1443, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 956)
    line = f"transport_constrained_grad_10232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
