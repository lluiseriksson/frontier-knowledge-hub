"""Exact-Q verifier for arXiv:2612.00287 (Quantum thermodynamics two-point work telescopy & closed-cycle zero work)."""
import hashlib

def main():
    e0, e1, e2 = 15, 42, 29
    w01, w12, w20 = e1 - e0, e2 - e1, e0 - e2
    assert w01 + w12 == e2 - e0 and w01 + w12 + w20 == 0
    line = f"w01={w01} w12={w12} w20={w20} cycle_work={w01 + w12 + w20}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
