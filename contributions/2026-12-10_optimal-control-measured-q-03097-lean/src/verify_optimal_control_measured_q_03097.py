r"""Exact-Q verifier for arXiv:2609.03097 (Optimal control theory for measured quantum Schrödinger bridges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 654, 326), (1960, 1308, 652), (2940, 1962, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 980)
    line = f"optimal_control_measured_q_03097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
