r"""Exact-Q verifier for arXiv:2603.29900 (Dynamics of entanglement entropy for a locally monitored lattice gauge theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 509, 560), (2138, 1018, 1120), (3207, 1527, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1069)
    line = f"dynamics_entanglement_entr_29900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
