"""Exact-Q verifier for arXiv:2612.00884 (BFSS Matrix-theory two-cluster block-diagonal + off-diagonal stretched-string DOF identity)."""
import hashlib

def main():
    n1, n2 = 5, 7
    tot = (n1 + n2) ** 2
    diag = n1 * n1 + n2 * n2
    off = 2 * n1 * n2
    assert tot == diag + off == 144 and off == 70
    line = f"N1={n1} N2={n2} diag_dof={diag} offdiag_strings={off} total_N2={tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
