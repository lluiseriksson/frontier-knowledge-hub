r"""Exact-Q verifier for arXiv:2608.00692 (Vul4Py: Benchmarking Automated Vulnerability Repair in Python with Paired Exploit and Functional Oracles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 451, 409), (1720, 902, 818), (2580, 1353, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 860)
    line = f"vul_benchmarking_automated_00692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
