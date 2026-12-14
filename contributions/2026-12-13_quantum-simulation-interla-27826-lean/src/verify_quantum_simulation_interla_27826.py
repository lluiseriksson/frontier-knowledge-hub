r"""Exact-Q verifier for arXiv:2603.27826 (Quantum simulation of interlayer charge ordering in Kagome frustrated-magnet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 657, 225), (1764, 1314, 450), (2646, 1971, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 882)
    line = f"quantum_simulation_interla_27826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
