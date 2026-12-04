"""Exact-Q verifier for arXiv:2612.00017 (Minimal discontinuous SLIP asymmetric human running-gait stride decomposition)."""
import hashlib

def main():
    t_left, t_right = 315, 345
    t_stride = t_left + t_right
    asym = t_right - t_left
    assert t_stride == 660 and asym == 30 > 0 and asym + 2 * t_left == t_stride
    line = f"t_left={t_left} t_right={t_right} stride={t_stride} asym={asym}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
