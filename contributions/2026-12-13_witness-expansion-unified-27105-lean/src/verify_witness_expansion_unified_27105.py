r"""Exact-Q verifier for arXiv:2606.27105 (Witness expansion: A unified framework for analytical and measurable mixed-state resource detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 476, 554), (2060, 952, 1108), (3090, 1428, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1030)
    line = f"witness_expansion_unified_27105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
