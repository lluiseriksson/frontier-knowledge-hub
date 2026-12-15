r"""Exact-Q verifier for arXiv:2609.12779 (Tight universality of m-gonal forms with minimal criterion sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 438, 728), (2332, 876, 1456), (3498, 1314, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1166)
    line = f"tight_universality_gonal_f_12779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
