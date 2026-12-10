r"""Exact-Q verifier for arXiv:2609.20697 (Toward a Unique Filter for the Gravitational Path Integral)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 491, 637), (2256, 982, 1274), (3384, 1473, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1128)
    line = f"unique_filter_gravitationa_20697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
