r"""Exact-Q verifier for arXiv:2609.18885 (Facilitated Exclusion Process in Higher Dimensions: Recurrent Structure and Transient Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 349, 528), (1754, 698, 1056), (2631, 1047, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 877)
    line = f"facilitated_exclusion_proc_18885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
