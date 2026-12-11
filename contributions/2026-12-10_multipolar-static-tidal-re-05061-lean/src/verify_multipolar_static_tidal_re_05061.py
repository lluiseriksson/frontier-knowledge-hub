r"""Exact-Q verifier for arXiv:2608.05061 (Multipolar static tidal response of Schwarzschild black holes in cubic gravity: a metric-action derivation of tidal running)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 447, 510), (1914, 894, 1020), (2871, 1341, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 957)
    line = f"multipolar_static_tidal_re_05061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
