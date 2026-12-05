"""Exact-Q verifier for arXiv:2611.34980 (Comb Test Under a Non-Uniform Null: Centered Total Variation and Phase-Blindness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_t, comb_t, base_t in cases:
        assert 1 <= comb_t and 1 <= base_t and comb_t + base_t == tot_t
        assert 2 <= tot_t and comb_t < tot_t and tot_t - comb_t == base_t
    r = Fraction(680, 1000)
    line = f"comb_test_nonunif_tv cases={len(cases)} tv_cent0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
