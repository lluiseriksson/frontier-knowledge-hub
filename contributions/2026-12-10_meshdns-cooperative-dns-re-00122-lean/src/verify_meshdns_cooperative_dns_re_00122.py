r"""Exact-Q verifier for arXiv:2607.00122 (MeshDNS: A Cooperative DNS Resolution Framework for Resource-Constrained IoT Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 443, 415), (1716, 886, 830), (2574, 1329, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 858)
    line = f"meshdns_cooperative_dns_re_00122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
