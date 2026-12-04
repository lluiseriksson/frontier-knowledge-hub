"""Exact-Q verifier for arXiv:2612.01389 (Greedy Hadamard alignment orthogonal energy preservation on 4D vector)."""
import hashlib

def main():
    x = [3, -1, 2, 4]
    y = [
        x[0] + x[1] + x[2] + x[3],
        x[0] - x[1] + x[2] - x[3],
        x[0] + x[1] - x[2] - x[3],
        x[0] - x[1] - x[2] + x[3],
    ]
    lhs = sum(v * v for v in y)
    rhs = 4 * sum(v * v for v in x)
    assert lhs == rhs == 120
    line = f"norm2_x={sum(v * v for v in x)} norm2_Hx={lhs} scale_4x={rhs}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
