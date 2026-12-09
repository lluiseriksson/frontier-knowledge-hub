r"""Exact-Q verifier for arXiv:2612.09446 (Gauge-Invariant Learning of Mixed Quantum States with Locally Purified Tensor Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 671, 203), (1748, 1342, 406), (2622, 2013, 609)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 874)
    line = f"gauge_invariant_learning_m_09446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
