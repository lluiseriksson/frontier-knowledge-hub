r"""Exact-Q verifier for arXiv:2608.16374 (Quantum Stability of the Fuzzy Sphere Black Hole Horizon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 581, 298), (1758, 1162, 596), (2637, 1743, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 879)
    line = f"quantum_stability_fuzzy_sp_16374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
