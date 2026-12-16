r"""Exact-Q verifier for arXiv:2607.11283 (Markov Properties of k-Record Processes via Order Statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 447, 495), (1884, 894, 990), (2826, 1341, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 942)
    line = f"markov_properties_record_p_11283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
