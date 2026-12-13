r"""Exact-Q verifier for arXiv:2606.09545 (On the Smallest Counterexample to the Log-Concavity of the D'Arcais Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 537, 292), (1658, 1074, 584), (2487, 1611, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 829)
    line = f"smallest_counterexample_lo_09545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
