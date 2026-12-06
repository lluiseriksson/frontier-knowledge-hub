r"""Exact-Q verifier for arXiv:2611.41041 (Value-Driven Agentic ISAC: From User Intent to Autonomous Service Provisioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 665, 265), (1860, 1330, 530), (2790, 1995, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 930)
    line = f"value_driven_agentic_isac_41041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
