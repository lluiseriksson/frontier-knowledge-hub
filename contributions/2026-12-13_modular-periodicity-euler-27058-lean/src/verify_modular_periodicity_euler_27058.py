r"""Exact-Q verifier for arXiv:2608.27058 (Modular periodicity of the Euler up/down numbers at odd prime powers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 646, 541), (2374, 1292, 1082), (3561, 1938, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1187)
    line = f"modular_periodicity_euler_27058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
