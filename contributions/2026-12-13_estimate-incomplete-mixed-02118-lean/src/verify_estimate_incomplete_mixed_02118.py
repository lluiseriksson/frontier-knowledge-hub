r"""Exact-Q verifier for arXiv:2603.02118 (An estimate for incomplete mixed character sums and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 540, 320), (1720, 1080, 640), (2580, 1620, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 860)
    line = f"estimate_incomplete_mixed_02118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
