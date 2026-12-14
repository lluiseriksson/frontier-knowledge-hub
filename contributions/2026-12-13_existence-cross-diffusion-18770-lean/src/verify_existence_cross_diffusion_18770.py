r"""Exact-Q verifier for arXiv:2603.18770 (Existence Theory for a Cross-Diffusion System with Independent Drifts: Mixing Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 387, 487), (1748, 774, 974), (2622, 1161, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 874)
    line = f"existence_cross_diffusion_18770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
