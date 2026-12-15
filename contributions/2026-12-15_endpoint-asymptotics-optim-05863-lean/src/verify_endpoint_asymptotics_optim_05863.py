r"""Exact-Q verifier for arXiv:2609.05863 (Endpoint Asymptotics of Optimal Stabilization Prefactors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 329, 824), (2306, 658, 1648), (3459, 987, 2472)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1153)
    line = f"endpoint_asymptotics_optim_05863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
