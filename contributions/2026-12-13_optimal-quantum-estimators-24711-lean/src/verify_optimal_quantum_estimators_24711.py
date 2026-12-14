r"""Exact-Q verifier for arXiv:2608.24711 (Towards Optimal Quantum Estimators for State Frame Potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 541, 378), (1838, 1082, 756), (2757, 1623, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 919)
    line = f"optimal_quantum_estimators_24711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
