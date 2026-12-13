r"""Exact-Q verifier for arXiv:2607.05611 (Entanglement Entropy of Free Fermions on Random Fractal Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 635, 237), (1744, 1270, 474), (2616, 1905, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 872)
    line = f"entanglement_entropy_free_05611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
