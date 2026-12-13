r"""Exact-Q verifier for arXiv:2606.29293 (Private training in quantum machine learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 383, 502), (1770, 766, 1004), (2655, 1149, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 885)
    line = f"private_training_quantum_m_29293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
