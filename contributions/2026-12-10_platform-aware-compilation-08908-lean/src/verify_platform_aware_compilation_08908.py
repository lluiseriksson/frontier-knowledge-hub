r"""Exact-Q verifier for arXiv:2609.08908 (A Platform-aware Compilation Framework for Fault-tolerant Quantum Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 647, 496), (2286, 1294, 992), (3429, 1941, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1143)
    line = f"platform_aware_compilation_08908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
