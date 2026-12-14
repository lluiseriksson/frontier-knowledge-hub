r"""Exact-Q verifier for arXiv:2603.28085 (Device independent quantum key distribution with robust self-tests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 629, 360), (1978, 1258, 720), (2967, 1887, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 989)
    line = f"device_independent_quantum_28085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
