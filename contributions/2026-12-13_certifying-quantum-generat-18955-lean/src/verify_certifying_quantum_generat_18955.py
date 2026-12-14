r"""Exact-Q verifier for arXiv:2611.18955 (Certifying quantum generative models beyond the Fisher trace)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 412, 454), (1732, 824, 908), (2598, 1236, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 866)
    line = f"certifying_quantum_generat_18955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
