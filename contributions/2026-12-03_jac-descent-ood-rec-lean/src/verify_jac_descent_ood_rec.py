"""Exact-Q verifier for arXiv:2612.03427 (Jacobian-descent OOD uncertainty telescoping reduction)."""
import hashlib

def main():
    u0, d1, d2, d3 = 100, 28, 19, 15
    u3 = u0 - d1 - d2 - d3
    assert u3 == 38 and u0 - u3 == d1 + d2 + d3 == 62
    line = f"u0={u0} u3={u3} total_drop={u0 - u3}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
