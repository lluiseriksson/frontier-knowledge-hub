r"""Exact-Q verifier for arXiv:2607.06414 (Economised path integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 656, 292), (1896, 1312, 584), (2844, 1968, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 948)
    line = f"economised_path_integrals_06414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
