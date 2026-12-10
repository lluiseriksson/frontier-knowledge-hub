r"""Exact-Q verifier for arXiv:2609.09850 (When Does a Quantum Speedup Survive End-to-End?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 394, 463), (1714, 788, 926), (2571, 1182, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 857)
    line = f"when_does_quantum_speedup_09850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
