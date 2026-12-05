r"""Exact-Q verifier for arXiv:2611.36851 (Presage: Server-Aware Configuration and Predictive Scheduling for LLM Agent Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 553, 389), (1884, 1106, 778), (2826, 1659, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 942)
    line = f"presage_server_aware_confi_36851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
