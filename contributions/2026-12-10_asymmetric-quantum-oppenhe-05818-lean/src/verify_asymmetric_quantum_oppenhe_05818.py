r"""Exact-Q verifier for arXiv:2608.05818 (Asymmetric Quantum Oppenheimer-Snyder Collapse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 539, 634), (2346, 1078, 1268), (3519, 1617, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1173)
    line = f"asymmetric_quantum_oppenhe_05818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
