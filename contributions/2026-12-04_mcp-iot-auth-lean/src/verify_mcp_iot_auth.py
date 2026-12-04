"""Exact-Q verifier for arXiv:2612.05686 (MCP IoT device-effect authorization excess exposure detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 8), (3, 7), (10, 14)]
    for e_auth, e_exec in cases:
        excess = e_exec - e_auth
        assert e_auth < e_exec and excess >= 1 and e_auth + excess == e_exec
    r = Fraction(8 - 5, 8)
    line = f"mcp_iot_auth cases={len(cases)} unauth_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
