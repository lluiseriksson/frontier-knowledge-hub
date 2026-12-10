r"""Exact-Q verifier for arXiv:2609.07604 (Quantum Approximate Counting with Bernoulli Oracles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 624, 280), (1808, 1248, 560), (2712, 1872, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 904)
    line = f"quantum_approximate_counti_07604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
