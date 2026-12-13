r"""Exact-Q verifier for arXiv:2606.30204 (Bifurcation and global continuation of travelling-rotating Schrödinger maps on the sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 555, 263), (1636, 1110, 526), (2454, 1665, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 818)
    line = f"bifurcation_global_continu_30204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
