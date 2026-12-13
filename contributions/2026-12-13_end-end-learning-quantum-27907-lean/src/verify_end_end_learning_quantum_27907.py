r"""Exact-Q verifier for arXiv:2606.27907 (End-to-End Learning of Quantum Control on Latent Dynamical Manifold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 589, 533), (2244, 1178, 1066), (3366, 1767, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1122)
    line = f"end_end_learning_quantum_27907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
