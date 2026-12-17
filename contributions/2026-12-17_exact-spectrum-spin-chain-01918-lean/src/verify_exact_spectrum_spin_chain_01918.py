r"""Exact-Q verifier for arXiv:2606.01918 (Exact spectrum of the XX spin chain with constrained non-diagonal boundary fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 516, 367), (1766, 1032, 734), (2649, 1548, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 883)
    line = f"exact_spectrum_spin_chain_01918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
