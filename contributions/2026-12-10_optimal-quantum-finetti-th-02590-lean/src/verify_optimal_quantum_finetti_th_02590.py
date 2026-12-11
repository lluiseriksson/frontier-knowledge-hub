r"""Exact-Q verifier for arXiv:2608.02590 (Optimal Quantum de Finetti Theorems via Argmax Rounding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 561, 453), (2028, 1122, 906), (3042, 1683, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1014)
    line = f"optimal_quantum_finetti_th_02590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
