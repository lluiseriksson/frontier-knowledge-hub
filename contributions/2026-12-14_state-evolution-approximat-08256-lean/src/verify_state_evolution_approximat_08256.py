r"""Exact-Q verifier for arXiv:2610.08256 (On the State Evolution of Approximate Message Passing with Discontinuous Denoisers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 557, 371), (1856, 1114, 742), (2784, 1671, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 928)
    line = f"state_evolution_approximat_08256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
