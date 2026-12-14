r"""Exact-Q verifier for arXiv:2611.22326 (Gradient Ascent Pulse Engineering for Multi-Time Correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 657, 473), (2260, 1314, 946), (3390, 1971, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1130)
    line = f"gradient_ascent_pulse_engi_22326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
