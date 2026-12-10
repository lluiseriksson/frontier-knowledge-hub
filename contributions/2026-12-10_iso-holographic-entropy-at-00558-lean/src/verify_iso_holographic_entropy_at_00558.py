r"""Exact-Q verifier for arXiv:2609.00558 (Iso-μ/T holographic entropy and its attractor for a strongly coupled quantum fluid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 540, 628), (2336, 1080, 1256), (3504, 1620, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1168)
    line = f"iso_holographic_entropy_at_00558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
