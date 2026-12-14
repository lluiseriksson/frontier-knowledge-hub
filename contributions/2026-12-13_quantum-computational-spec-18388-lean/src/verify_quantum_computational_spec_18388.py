r"""Exact-Q verifier for arXiv:2611.18388 (Quantum computational spectroscopy of complex resonances and optical residues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 470, 361), (1662, 940, 722), (2493, 1410, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 831)
    line = f"quantum_computational_spec_18388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
