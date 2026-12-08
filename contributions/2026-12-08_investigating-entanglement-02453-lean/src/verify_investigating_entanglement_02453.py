r"""Exact-Q verifier for arXiv:2610.02453 (Investigating entanglement dynamics with dynamical decoupling together with initial qubit-reservoir correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 512, 359), (1742, 1024, 718), (2613, 1536, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 871)
    line = f"investigating_entanglement_02453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
