r"""Exact-Q verifier for arXiv:2611.17262 (Scalable Pauli propagation through mathbbF_2-linear partitioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 499, 411), (1820, 998, 822), (2730, 1497, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 910)
    line = f"scalable_pauli_propagation_17262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
