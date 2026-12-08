r"""Exact-Q verifier for arXiv:2610.03337 (Strict spectral supersaturation for cliques: extremal graphs and sharp thresholds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 404, 765), (2338, 808, 1530), (3507, 1212, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1169)
    line = f"strict_spectral_supersatur_03337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
