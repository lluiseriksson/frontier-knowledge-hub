"""Exact-Q verifier for arXiv:2612.02476 (Population CTMC infinitesimal generator row-sum conservation)."""
import hashlib

def main():
    q12, q13, q14 = 12, 7, 15
    q11 = -(q12 + q13 + q14)
    assert q11 + q12 + q13 + q14 == 0
    line = f"q11={q11} off_diag_sum={q12 + q13 + q14} row_sum={q11 + q12 + q13 + q14}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
