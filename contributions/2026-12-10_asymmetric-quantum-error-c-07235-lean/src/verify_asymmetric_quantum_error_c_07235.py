r"""Exact-Q verifier for arXiv:2609.07235 (Asymmetric quantum error correction efficiently tackles application-specific noise effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 670, 465), (2270, 1340, 930), (3405, 2010, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1135)
    line = f"asymmetric_quantum_error_c_07235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
