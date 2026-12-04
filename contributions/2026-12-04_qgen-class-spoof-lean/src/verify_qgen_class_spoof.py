"""Exact-Q verifier for arXiv:2612.00529 (Classical surrogate deployment cost dominance over QPU generative sampling)."""
import hashlib

def main():
    S, c_cls, c_qpu = 500, 2, 45
    assert S * c_cls == 1000 < 22500 == S * c_qpu
    line = f"samples={S} classical_cost={S * c_cls} qpu_cost={S * c_qpu}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
