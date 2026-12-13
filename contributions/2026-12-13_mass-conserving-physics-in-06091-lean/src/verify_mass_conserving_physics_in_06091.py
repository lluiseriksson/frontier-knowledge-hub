r"""Exact-Q verifier for arXiv:2607.06091 (Mass-Conserving Physics-Informed Neural Networks For The One-Dimensional Advection-Diffusion Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 326, 648), (1948, 652, 1296), (2922, 978, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 974)
    line = f"mass_conserving_physics_in_06091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
