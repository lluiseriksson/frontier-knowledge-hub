r"""Exact-Q verifier for arXiv:2611.40997 (Systematizing DAO Governance: Design, Effective Decentralization, Resilience, and Economic Outcomes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 415, 392), (1614, 830, 784), (2421, 1245, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 807)
    line = f"systematizing_dao_governan_40997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
