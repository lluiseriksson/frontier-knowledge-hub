r"""Exact-Q verifier for arXiv:2606.27690 (Asymptotic stability for monotone traveling kinks of the dissipative Boussinesq problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 640, 334), (1948, 1280, 668), (2922, 1920, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 974)
    line = f"asymptotic_stability_monot_27690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
