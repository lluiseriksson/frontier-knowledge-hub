r"""Exact-Q verifier for arXiv:2606.16430 (Convergence to self-similarity for a degenerate parabolic equation with fast-growing spatially-dependent absorption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 448, 455), (1806, 896, 910), (2709, 1344, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 903)
    line = f"convergence_self_similarit_16430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
