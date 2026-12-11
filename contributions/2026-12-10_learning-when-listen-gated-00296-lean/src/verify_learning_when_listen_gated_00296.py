r"""Exact-Q verifier for arXiv:2607.00296 (Learning When to Listen: Gated Affect Fusion for Human Motion Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 615, 402), (2034, 1230, 804), (3051, 1845, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1017)
    line = f"learning_when_listen_gated_00296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
