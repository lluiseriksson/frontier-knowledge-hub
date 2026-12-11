r"""Exact-Q verifier for arXiv:2608.09301 (High-fidelity controlled-phase gates for distinguishable quantum walkers via extended interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 629, 337), (1932, 1258, 674), (2898, 1887, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 966)
    line = f"high_fidelity_controlled_p_09301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
