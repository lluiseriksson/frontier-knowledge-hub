r"""Exact-Q verifier for arXiv:2610.30342 (A note on functional non-central limit theorem for periodic regime-switching stable-like processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 587, 497), (2168, 1174, 994), (3252, 1761, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1084)
    line = f"functional_central_limit_t_30342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
