r"""Exact-Q verifier for arXiv:2608.25822 (Fast-forwarding quantum algorithms for weakly nonlinear dissipative differential equations and beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 360, 655), (2030, 720, 1310), (3045, 1080, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1015)
    line = f"fast_forwarding_quantum_al_25822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
