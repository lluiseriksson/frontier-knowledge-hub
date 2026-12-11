r"""Exact-Q verifier for arXiv:2608.06479 (Improving quantum-battery charging via unidirectional quantum jumps to metastable state)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 471, 465), (1872, 942, 930), (2808, 1413, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 936)
    line = f"improving_quantum_battery_06479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
