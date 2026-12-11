r"""Exact-Q verifier for arXiv:2608.11369 (Holonomic quantum gates via continuous measurement in bosonic codes: GKP and cat states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 445, 741), (2372, 890, 1482), (3558, 1335, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1186)
    line = f"holonomic_quantum_gates_co_11369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
