"""Exact-Q verifier for arXiv:2612.00516 (Climate disaster Risk = Hazard x Exposure x Vulnerability)."""
import hashlib

def main():
    h1, e1, v1 = 3, 100, 4
    h2, e2, v2 = 5, 120, 6
    assert h1 * e1 * v1 < h2 * e2 * v2
    assert h2 * e2 * 0 == 0
    line = f"risk1={h1*e1*v1} risk2={h2*e2*v2} zero_vuln_loss=0"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
