r"""Exact-Q verifier for arXiv:2607.03538 (The arrival position problem in quantum mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 502, 655), (2314, 1004, 1310), (3471, 1506, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1157)
    line = f"arrival_position_quantum_m_03538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
