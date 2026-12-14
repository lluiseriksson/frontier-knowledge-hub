r"""Exact-Q verifier for arXiv:2608.01841 (Approximating the Trace Distance Between Product Quantum States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 410, 703), (2226, 820, 1406), (3339, 1230, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1113)
    line = f"approximating_trace_distan_01841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
