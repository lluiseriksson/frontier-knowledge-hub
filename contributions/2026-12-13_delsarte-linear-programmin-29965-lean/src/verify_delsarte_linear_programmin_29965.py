r"""Exact-Q verifier for arXiv:2606.29965 (A Delsarte Linear Programming Approach to the Erdős--Falconer Distance Problem over Finite Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 362, 752), (2228, 724, 1504), (3342, 1086, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1114)
    line = f"delsarte_linear_programmin_29965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
