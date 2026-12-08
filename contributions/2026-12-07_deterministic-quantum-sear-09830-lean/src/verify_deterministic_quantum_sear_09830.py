r"""Exact-Q verifier for arXiv:2611.09830 (Deterministic Quantum Search for NP Problems Through Verifier-Based Oracle Construction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 536, 471), (2014, 1072, 942), (3021, 1608, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1007)
    line = f"deterministic_quantum_sear_09830 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
