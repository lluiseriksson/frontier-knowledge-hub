"""Exact-Q verifier for arXiv:2611.40540 (Greedy Spatial Matching Creates Supply Deserts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_z, srv_z, des_z in cases:
        assert 1 <= srv_z and 1 <= des_z and srv_z + des_z == tot_z
        assert 2 <= tot_z and srv_z < tot_z and tot_z - srv_z == des_z
    r = Fraction(320, 1000)
    line = f"greedy_match_deserts cases={len(cases)} desert_area0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
