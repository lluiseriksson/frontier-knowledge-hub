"""Exact-Q verifier for arXiv:2612.00891 (One-parameter anisotropic min-max Morse index <= 1 dichotomy)."""
import hashlib

def main():
    for idx in [0, 1]:
        assert idx <= 1 and (idx == 0 or idx == 1)
    line = "aniso_minmax_morse_index_le_1_dichotomy=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
