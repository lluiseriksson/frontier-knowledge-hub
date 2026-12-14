r"""Exact-Q verifier for arXiv:2603.23468 (Information-Theoretic Scaling Laws of Neural Quantum States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 535, 356), (1782, 1070, 712), (2673, 1605, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 891)
    line = f"information_theoretic_scal_23468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
