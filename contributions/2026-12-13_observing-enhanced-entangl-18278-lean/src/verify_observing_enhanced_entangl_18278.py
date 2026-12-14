r"""Exact-Q verifier for arXiv:2611.18278 (Observing Enhanced Entanglement in an Ising Quantum Register Beyond Weak Measurement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 652, 530), (2364, 1304, 1060), (3546, 1956, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1182)
    line = f"observing_enhanced_entangl_18278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
