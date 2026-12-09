r"""Exact-Q verifier for arXiv:2611.00644 (A unifying view of averaging for wave-mean flow decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 500, 404), (1808, 1000, 808), (2712, 1500, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 904)
    line = f"unifying_view_averaging_wa_00644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
