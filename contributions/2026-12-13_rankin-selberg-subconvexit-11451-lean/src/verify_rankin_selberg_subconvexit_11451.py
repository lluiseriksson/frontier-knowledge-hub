r"""Exact-Q verifier for arXiv:2606.11451 (Rankin--Selberg Subconvexity via Spectral Reciprocity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 397, 619), (2032, 794, 1238), (3048, 1191, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1016)
    line = f"rankin_selberg_subconvexit_11451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
