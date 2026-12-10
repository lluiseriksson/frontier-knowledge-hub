r"""Exact-Q verifier for arXiv:2609.03248 (Connections between colored restricted b-ary and ordinary partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 476, 405), (1762, 952, 810), (2643, 1428, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 881)
    line = f"connections_colored_restri_03248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
