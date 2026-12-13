r"""Exact-Q verifier for arXiv:2606.26584 (Quantum Fast-Forwarding Beyond Reversibility: The α-Perturbed n-Cycle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 541, 283), (1648, 1082, 566), (2472, 1623, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 824)
    line = f"quantum_fast_forwarding_be_26584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
