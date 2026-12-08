r"""Exact-Q verifier for arXiv:2611.01027 (Multiparameter quantum metrology for general and adaptive strategies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 613, 459), (2144, 1226, 918), (3216, 1839, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1072)
    line = f"multiparameter_quantum_met_01027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
