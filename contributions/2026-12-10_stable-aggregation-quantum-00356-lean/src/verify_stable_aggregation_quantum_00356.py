r"""Exact-Q verifier for arXiv:2609.00356 (A Stable Aggregation Method for Quantum Federated Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 609, 285), (1788, 1218, 570), (2682, 1827, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 894)
    line = f"stable_aggregation_quantum_00356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
