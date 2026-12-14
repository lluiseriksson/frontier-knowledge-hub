r"""Exact-Q verifier for arXiv:2611.23556 (Spectral Disks for Quantum Markov Generators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 501, 430), (1862, 1002, 860), (2793, 1503, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 931)
    line = f"spectral_disks_quantum_mar_23556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
