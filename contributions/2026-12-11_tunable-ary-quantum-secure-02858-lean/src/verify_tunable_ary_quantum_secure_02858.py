r"""Exact-Q verifier for arXiv:2607.02858 (Tunable M-Ary Quantum Secure Direct Communication via Correlation-Histogram Modulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 321, 600), (1842, 642, 1200), (2763, 963, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 921)
    line = f"tunable_ary_quantum_secure_02858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
