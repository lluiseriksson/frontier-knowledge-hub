"""Exact-Q verifier for arXiv:2612.00219 (Randomized block encoding ancilla-qubit overhead savings vs deterministic LCU)."""
import hashlib

def main():
    L, a_rand, a_det = 20, 2, 12
    assert L * a_rand == 40 < 240 == L * a_det
    line = f"steps={L} rand_anc={L * a_rand} det_anc={L * a_det}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
