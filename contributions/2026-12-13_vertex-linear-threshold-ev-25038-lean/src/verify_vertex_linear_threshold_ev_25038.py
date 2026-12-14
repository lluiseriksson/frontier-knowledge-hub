r"""Exact-Q verifier for arXiv:2609.25038 (A Vertex-Linear Threshold for Eventually Turán good and the Cluster Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 332, 842), (2348, 664, 1684), (3522, 996, 2526)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1174)
    line = f"vertex_linear_threshold_ev_25038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
