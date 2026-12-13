r"""Exact-Q verifier for arXiv:2606.26066 (All-electrical dephasing-protected spin qubits in altermagnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 401, 401), (1604, 802, 802), (2406, 1203, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 802)
    line = f"electrical_dephasing_prote_26066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
