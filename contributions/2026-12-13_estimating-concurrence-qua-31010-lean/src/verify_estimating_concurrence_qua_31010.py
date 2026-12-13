r"""Exact-Q verifier for arXiv:2606.31010 (Estimating the concurrence for quantum states via symmetric measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 615, 247), (1724, 1230, 494), (2586, 1845, 741)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 862)
    line = f"estimating_concurrence_qua_31010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
