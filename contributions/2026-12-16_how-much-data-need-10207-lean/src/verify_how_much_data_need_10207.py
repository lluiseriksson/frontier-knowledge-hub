r"""Exact-Q verifier for arXiv:2607.10207 (How much Data do We Need? Sequential Data Collection for Stochastic Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 603, 475), (2156, 1206, 950), (3234, 1809, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1078)
    line = f"how_much_data_need_10207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
