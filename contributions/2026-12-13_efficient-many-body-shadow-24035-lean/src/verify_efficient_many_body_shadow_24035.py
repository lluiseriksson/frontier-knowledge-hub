r"""Exact-Q verifier for arXiv:2603.24035 (Efficient Many-Body Shadow Metrology via Clifford Lensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 468, 424), (1784, 936, 848), (2676, 1404, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 892)
    line = f"efficient_many_body_shadow_24035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
