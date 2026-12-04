"""Exact-Q verifier for humanfia/math Erdos #352 (planar triangle-area avoidance quadratic dilation scaling)."""
import hashlib

def twice_signed_area(x1, y1, x2, y2, x3, y3):
    return (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)

def main():
    a0 = twice_signed_area(0, 0, 2, 1, 1, 3)
    assert a0 == 5
    for k in (1, 2, 3, 5):
        ak = twice_signed_area(0, 0, 2 * k, k, k, 3 * k)
        assert ak == k * k * a0
    line = f"base_2area={a0} scale_k=5_2area={25 * a0} quadratic_scaling=EXACT"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
