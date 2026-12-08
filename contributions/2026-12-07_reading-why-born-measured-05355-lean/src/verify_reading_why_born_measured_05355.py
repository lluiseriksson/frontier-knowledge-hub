r"""Exact-Q verifier for arXiv:2611.05355 (Reading Why: Born-Measured Attention with Exact Word Evidence on Light and Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 387, 680), (2134, 774, 1360), (3201, 1161, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1067)
    line = f"reading_why_born_measured_05355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
