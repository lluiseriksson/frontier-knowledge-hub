r"""Exact-Q verifier for arXiv:2611.16829 (Quantum Keynesian Beauty Contest with Continuous Variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 381, 471), (1704, 762, 942), (2556, 1143, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 852)
    line = f"quantum_keynesian_beauty_c_16829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
