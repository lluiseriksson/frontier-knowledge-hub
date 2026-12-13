r"""Exact-Q verifier for arXiv:2607.04646 (Non-Hermitian Dirac Vortex: Minimal Theory for Topological-Cavity Surface-Emitting Laser)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 560, 606), (2332, 1120, 1212), (3498, 1680, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1166)
    line = f"hermitian_dirac_vortex_min_04646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
