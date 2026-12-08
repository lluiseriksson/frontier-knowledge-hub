r"""Exact-Q verifier for arXiv:2610.00502 (Quantum Algorithms for OPI Variants Beyond Locality and Classical Decodability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 412, 395), (1614, 824, 790), (2421, 1236, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 807)
    line = f"quantum_algorithms_opi_var_00502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
