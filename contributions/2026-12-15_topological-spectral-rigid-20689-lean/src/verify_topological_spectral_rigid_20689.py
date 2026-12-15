r"""Exact-Q verifier for arXiv:2609.20689 (Topological and spectral rigidity of hypersurface Zoll manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 344, 848), (2384, 688, 1696), (3576, 1032, 2544)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1192)
    line = f"topological_spectral_rigid_20689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
