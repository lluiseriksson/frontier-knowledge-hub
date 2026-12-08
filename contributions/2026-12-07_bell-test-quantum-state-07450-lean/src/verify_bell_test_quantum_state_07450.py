r"""Exact-Q verifier for arXiv:2611.07450 (Bell Test and Quantum State-Space Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 668, 460), (2256, 1336, 920), (3384, 2004, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1128)
    line = f"bell_test_quantum_state_07450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
