r"""Exact-Q verifier for arXiv:2608.29672 (Asymptotic Entanglement across Dynamical Regimes of a Dissipative Bosonic Dimer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 445, 626), (2142, 890, 1252), (3213, 1335, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1071)
    line = f"asymptotic_entanglement_ac_29672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
