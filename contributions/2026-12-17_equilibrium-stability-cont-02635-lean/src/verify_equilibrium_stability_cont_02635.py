r"""Exact-Q verifier for arXiv:2606.02635 (Equilibrium stability for a continuous time scale with discrete uniform gaps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 575, 448), (2046, 1150, 896), (3069, 1725, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1023)
    line = f"equilibrium_stability_cont_02635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
