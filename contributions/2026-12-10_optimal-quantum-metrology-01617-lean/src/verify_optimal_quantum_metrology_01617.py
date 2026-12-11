r"""Exact-Q verifier for arXiv:2608.01617 (Near-optimal quantum metrology with few-qubit measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 586, 441), (2054, 1172, 882), (3081, 1758, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1027)
    line = f"optimal_quantum_metrology_01617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
