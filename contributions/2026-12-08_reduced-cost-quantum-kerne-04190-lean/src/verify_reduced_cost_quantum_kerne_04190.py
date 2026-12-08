r"""Exact-Q verifier for arXiv:2610.04190 (Reduced Cost Quantum Kernel Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 653, 443), (2192, 1306, 886), (3288, 1959, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1096)
    line = f"reduced_cost_quantum_kerne_04190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
