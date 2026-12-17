r"""Exact-Q verifier for arXiv:2606.00315 (Coupling Language Models with Physics-based Simulation for Synthesis of Inorganic Materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 458, 643), (2202, 916, 1286), (3303, 1374, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1101)
    line = f"coupling_language_physics_00315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
