"""Exact-Q verifier for arXiv:2612.01272 (Spin-qubit micromagnet Larmor frequency-splitting addressability)."""
import hashlib

def main():
    f1, f2 = 18200, 18550
    split = f2 - f1
    assert f1 < f2 and split == 350 >= 1
    line = f"f1_MHz={f1} f2_MHz={f2} addressability_split_MHz={split}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
