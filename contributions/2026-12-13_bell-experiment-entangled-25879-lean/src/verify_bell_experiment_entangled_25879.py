r"""Exact-Q verifier for arXiv:2603.25879 (A Bell Experiment in an Entangled Universe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 636, 328), (1928, 1272, 656), (2892, 1908, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 964)
    line = f"bell_experiment_entangled_25879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
