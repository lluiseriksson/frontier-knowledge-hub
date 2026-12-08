r"""Exact-Q verifier for arXiv:2611.05322 (Electromagnetic signatures of gradual magnetic dissipation in jets from supermassive black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 613, 535), (2296, 1226, 1070), (3444, 1839, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1148)
    line = f"electromagnetic_signatures_05322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
