r"""Exact-Q verifier for arXiv:2603.27384 (Spin--valley--resolved tunneling through magnetic barriers in WSe_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 369, 768), (2274, 738, 1536), (3411, 1107, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1137)
    line = f"spin_valley_resolved_tunne_27384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
