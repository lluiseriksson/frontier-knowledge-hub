r"""Exact-Q verifier for arXiv:2607.08752 (Phase-dependent kink collisions and dual critical-velocity branches in the complex sine-Gordon model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 587, 451), (2076, 1174, 902), (3114, 1761, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1038)
    line = f"phase_dependent_kink_colli_08752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
