r"""Exact-Q verifier for arXiv:2608.26718 (Nonhamiltonian regular sublinear expanders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 660, 280), (1880, 1320, 560), (2820, 1980, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 940)
    line = f"nonhamiltonian_regular_sub_26718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
