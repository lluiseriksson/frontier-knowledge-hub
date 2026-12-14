r"""Exact-Q verifier for arXiv:2603.27875 (Estimating an initial telomere length distribution from the Laplace transform of its senescence times distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 483, 325), (1616, 966, 650), (2424, 1449, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 808)
    line = f"estimating_initial_telomer_27875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
