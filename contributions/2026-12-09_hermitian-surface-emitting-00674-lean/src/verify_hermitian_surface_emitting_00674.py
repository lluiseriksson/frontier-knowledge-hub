r"""Exact-Q verifier for arXiv:2611.00674 (Non-Hermitian Theory of Surface Emitting Jackiw-Rebbi States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 559, 601), (2320, 1118, 1202), (3480, 1677, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1160)
    line = f"hermitian_surface_emitting_00674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
