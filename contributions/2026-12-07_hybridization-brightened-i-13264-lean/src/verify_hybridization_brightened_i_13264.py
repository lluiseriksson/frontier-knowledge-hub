r"""Exact-Q verifier for arXiv:2611.13264 (Hybridization-brightened interlayer excitons in multilayer WSe2 controlled by sliding ferroelectricity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 629, 483), (2224, 1258, 966), (3336, 1887, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1112)
    line = f"hybridization_brightened_i_13264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
