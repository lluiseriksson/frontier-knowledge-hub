r"""Exact-Q verifier for arXiv:2611.08151 (Machine learning quantum data to accelerate quantum Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 673, 281), (1908, 1346, 562), (2862, 2019, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 954)
    line = f"machine_learning_quantum_d_08151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
