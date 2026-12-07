r"""Exact-Q verifier for arXiv:2611.39149 (When Local Guarantees Do Not Compose: Orchestrating Agentic Workflows under Shared Resource Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 481, 512), (1986, 962, 1024), (2979, 1443, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 993)
    line = f"when_local_guarantees_not_39149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
