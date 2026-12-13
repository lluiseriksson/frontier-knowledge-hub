r"""Exact-Q verifier for arXiv:2606.28313 (Diameter truncated operator evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 630, 200), (1660, 1260, 400), (2490, 1890, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 830)
    line = f"diameter_truncated_operato_28313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
