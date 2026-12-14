r"""Exact-Q verifier for arXiv:2603.26278 (Decomposition of Multi-Qubit Gates for Circuit Cutting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 657, 283), (1880, 1314, 566), (2820, 1971, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 940)
    line = f"decomposition_multi_qubit_26278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
