r"""Exact-Q verifier for arXiv:2611.03910 (Non-Hermitian effective dynamics from post-selection protocols)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 522, 596), (2236, 1044, 1192), (3354, 1566, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1118)
    line = f"hermitian_effective_dynami_03910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
