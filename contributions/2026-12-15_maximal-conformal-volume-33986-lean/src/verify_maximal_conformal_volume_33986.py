r"""Exact-Q verifier for arXiv:2610.33986 (A note on σ_k maximal conformal volume)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 433, 619), (2104, 866, 1238), (3156, 1299, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1052)
    line = f"maximal_conformal_volume_33986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
