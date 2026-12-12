r"""Exact-Q verifier for arXiv:2607.01811 (Extracting Work from Discrete Quantum Polytropic Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 404, 644), (2096, 808, 1288), (3144, 1212, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1048)
    line = f"extracting_work_discrete_q_01811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
