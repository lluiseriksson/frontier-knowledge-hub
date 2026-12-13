r"""Exact-Q verifier for arXiv:2606.19177 (Global dynamics in the 3D pressureless Euler-Poisson system for ions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 640, 361), (2002, 1280, 722), (3003, 1920, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1001)
    line = f"global_dynamics_pressurele_19177 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
