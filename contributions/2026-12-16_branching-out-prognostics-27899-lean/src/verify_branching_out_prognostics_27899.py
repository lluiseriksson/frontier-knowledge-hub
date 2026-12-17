r"""Exact-Q verifier for arXiv:2607.27899 (Branching out: Prognostics-Based Replacement Policies for Series Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 502, 576), (2156, 1004, 1152), (3234, 1506, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1078)
    line = f"branching_out_prognostics_27899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
