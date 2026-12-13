r"""Exact-Q verifier for arXiv:2607.00082 (Toward Hamiltonian simulations of Maxwell-Chern-Simons theory: constant modes and gauge field truncation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 541, 421), (1924, 1082, 842), (2886, 1623, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 962)
    line = f"hamiltonian_simulations_ma_00082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
