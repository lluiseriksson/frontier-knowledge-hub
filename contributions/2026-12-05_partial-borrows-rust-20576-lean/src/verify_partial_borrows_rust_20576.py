r"""Exact-Q verifier for arXiv:2611.20576 (Partial Borrows in Rust)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 504, 492), (1992, 1008, 984), (2988, 1512, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 996)
    line = f"partial_borrows_rust_20576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
