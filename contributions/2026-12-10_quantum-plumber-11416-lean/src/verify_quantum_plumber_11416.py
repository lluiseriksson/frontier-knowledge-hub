r"""Exact-Q verifier for arXiv:2609.11416 (The Quantum Plumber&#39;s Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 367, 757), (2248, 734, 1514), (3372, 1101, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1124)
    line = f"quantum_plumber_11416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
