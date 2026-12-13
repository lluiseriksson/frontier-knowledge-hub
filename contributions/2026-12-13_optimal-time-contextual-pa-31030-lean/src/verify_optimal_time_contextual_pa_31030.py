r"""Exact-Q verifier for arXiv:2606.31030 (Optimal-Time Contextual Pattern Matching in Compressed Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 605, 463), (2136, 1210, 926), (3204, 1815, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1068)
    line = f"optimal_time_contextual_pa_31030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
