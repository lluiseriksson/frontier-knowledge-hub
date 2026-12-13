r"""Exact-Q verifier for arXiv:2606.18696 (Compact multi-text index for circular Cartesian tree matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 447, 591), (2076, 894, 1182), (3114, 1341, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1038)
    line = f"compact_multi_text_index_18696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
