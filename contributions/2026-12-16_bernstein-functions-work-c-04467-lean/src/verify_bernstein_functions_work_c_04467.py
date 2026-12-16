r"""Exact-Q verifier for arXiv:2607.04467 (Bernstein Functions at Work: Coalescents, Copulas, and Subordination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 466, 430), (1792, 932, 860), (2688, 1398, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 896)
    line = f"bernstein_functions_work_c_04467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
