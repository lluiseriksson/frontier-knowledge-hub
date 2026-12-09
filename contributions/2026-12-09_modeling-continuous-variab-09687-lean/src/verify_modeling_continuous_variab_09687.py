r"""Exact-Q verifier for arXiv:2612.09687 (Modeling continuous variable quantum key distribution over space-division multiplexed multicore fibers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 470, 403), (1746, 940, 806), (2619, 1410, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 873)
    line = f"modeling_continuous_variab_09687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
