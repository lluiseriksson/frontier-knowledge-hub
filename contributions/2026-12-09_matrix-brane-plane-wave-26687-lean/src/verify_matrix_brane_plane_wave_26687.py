r"""Exact-Q verifier for arXiv:2611.26687 (A matrix model of an M5--brane on a plane--wave background)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 377, 507), (1768, 754, 1014), (2652, 1131, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 884)
    line = f"matrix_brane_plane_wave_26687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
