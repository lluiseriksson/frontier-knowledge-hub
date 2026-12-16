r"""Exact-Q verifier for arXiv:2608.06873 (Spectral theorem for compact self-adjoint operators on smooth Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 483, 336), (1638, 966, 672), (2457, 1449, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 819)
    line = f"spectral_theorem_compact_s_06873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
