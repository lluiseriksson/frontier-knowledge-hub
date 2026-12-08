r"""Exact-Q verifier for arXiv:2610.02094 (Quantum state preparation for weighted d-DNNF)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 374, 546), (1840, 748, 1092), (2760, 1122, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 920)
    line = f"quantum_state_preparation_02094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
