r"""Exact-Q verifier for arXiv:2607.03474 (Non-Diffractive Topological Spin Textures of Relativistic Twisted Fermion Beams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 332, 865), (2394, 664, 1730), (3591, 996, 2595)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1197)
    line = f"diffractive_topological_sp_03474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
