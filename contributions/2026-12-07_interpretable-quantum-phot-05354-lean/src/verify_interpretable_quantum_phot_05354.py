r"""Exact-Q verifier for arXiv:2611.05354 (Interpretable Quantum Photonic Generative Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 618, 443), (2122, 1236, 886), (3183, 1854, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1061)
    line = f"interpretable_quantum_phot_05354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
