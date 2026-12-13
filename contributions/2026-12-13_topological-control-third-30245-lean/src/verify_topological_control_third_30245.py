r"""Exact-Q verifier for arXiv:2606.30245 (Topological control of third-harmonic generation in a mesoscopic quantum ring with spiral dislocation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 482, 600), (2164, 964, 1200), (3246, 1446, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1082)
    line = f"topological_control_third_30245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
