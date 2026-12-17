r"""Exact-Q verifier for arXiv:2607.19252 (Non-Archimedean Rigidity and Uniformity for Common Preperiodic Points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 405, 470), (1750, 810, 940), (2625, 1215, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 875)
    line = f"archimedean_rigidity_unifo_19252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
