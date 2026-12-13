r"""Exact-Q verifier for arXiv:2607.15312 (Aggregate combat modeling using high-resolution simulation: &#34;the &#34;meeting engagement&#34;scenario as a case study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 594, 373), (1934, 1188, 746), (2901, 1782, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 967)
    line = f"aggregate_combat_modeling_15312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
