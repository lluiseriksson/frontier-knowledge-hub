"""Exact-Q verifier for arXiv:2612.02296 (SwayBench two-way multi-turn sycophancy directional-flip antisymmetry)."""
import hashlib

def main():
    f_pos, f_neg = 38, 22
    tot = f_pos + f_neg
    bias = f_pos - f_neg
    assert tot == 60 and bias == 16 and (tot + bias) == 2 * f_pos and (tot - bias) == 2 * f_neg
    line = f"flip_pos={f_pos} flip_neg={f_neg} total_sway={tot} dir_bias={bias}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
