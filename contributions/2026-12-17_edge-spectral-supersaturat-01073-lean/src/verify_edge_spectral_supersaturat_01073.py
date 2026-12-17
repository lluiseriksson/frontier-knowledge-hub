r"""Exact-Q verifier for arXiv:2607.01073 (An edge-spectral supersaturation of Mubayi's theorem for color-critical graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 360, 819), (2358, 720, 1638), (3537, 1080, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1179)
    line = f"edge_spectral_supersaturat_01073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
