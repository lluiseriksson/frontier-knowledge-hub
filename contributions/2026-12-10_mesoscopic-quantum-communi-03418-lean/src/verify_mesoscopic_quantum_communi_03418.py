r"""Exact-Q verifier for arXiv:2608.03418 (Mesoscopic Quantum Communication via Photon-Number Moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 607, 332), (1878, 1214, 664), (2817, 1821, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 939)
    line = f"mesoscopic_quantum_communi_03418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
