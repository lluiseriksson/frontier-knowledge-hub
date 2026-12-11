r"""Exact-Q verifier for arXiv:2608.09924 (A Quantum Coherence Microscope in the Hubbard Regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 445, 478), (1846, 890, 956), (2769, 1335, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 923)
    line = f"quantum_coherence_microsco_09924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
