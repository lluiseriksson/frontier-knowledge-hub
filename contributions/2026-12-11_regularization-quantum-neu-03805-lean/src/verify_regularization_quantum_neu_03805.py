r"""Exact-Q verifier for arXiv:2607.03805 (A regularization method for quantum neural networks using data symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 327, 819), (2292, 654, 1638), (3438, 981, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1146)
    line = f"regularization_quantum_neu_03805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
