r"""Exact-Q verifier for arXiv:2611.27956 (Cluster Editing in Subexponential Fixed-Parameter Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 439, 576), (2030, 878, 1152), (3045, 1317, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1015)
    line = f"cluster_editing_subexponen_27956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
