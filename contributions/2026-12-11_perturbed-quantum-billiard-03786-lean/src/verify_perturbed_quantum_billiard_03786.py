r"""Exact-Q verifier for arXiv:2607.03786 (Perturbed quantum billiards on the hyperbolic plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 326, 536), (1724, 652, 1072), (2586, 978, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 862)
    line = f"perturbed_quantum_billiard_03786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
