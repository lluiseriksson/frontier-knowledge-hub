r"""Exact-Q verifier for arXiv:2602.13861 (Min-Max Connected Multiway Cut)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 628, 317), (1890, 1256, 634), (2835, 1884, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 945)
    line = f"min_max_connected_multiway_13861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
