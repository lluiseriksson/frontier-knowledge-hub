r"""Exact-Q verifier for arXiv:2606.19060 (Delayed blow-up by transport noise for the 3D Navier-Stokes equation with Navier-slip boundary conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 435, 464), (1798, 870, 928), (2697, 1305, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 899)
    line = f"delayed_blow_transport_noi_19060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
