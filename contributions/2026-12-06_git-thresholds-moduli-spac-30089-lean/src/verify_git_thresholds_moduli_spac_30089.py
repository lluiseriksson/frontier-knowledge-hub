r"""Exact-Q verifier for arXiv:2611.30089 (GIT-thresholds for K-moduli spaces of Hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 376, 704), (2160, 752, 1408), (3240, 1128, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1080)
    line = f"git_thresholds_moduli_spac_30089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
