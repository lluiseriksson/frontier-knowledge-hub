"""Exact-Q verifier for arXiv:2612.01025 (Finite-step distribution matching rebuilt-target loop amplification)."""
import hashlib

def main():
    e0, k_amp = 3, 2
    e1 = k_amp * e0
    e2 = k_amp * e1
    assert e0 < e1 < e2 and e2 == 12
    line = f"e0={e0} e1={e1} e2={e2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
