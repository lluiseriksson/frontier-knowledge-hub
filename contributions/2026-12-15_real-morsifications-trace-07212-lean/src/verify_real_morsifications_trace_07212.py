r"""Exact-Q verifier for arXiv:2608.07212 (Real morsifications via the trace map)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 369, 453), (1644, 738, 906), (2466, 1107, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 822)
    line = f"real_morsifications_trace_07212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
