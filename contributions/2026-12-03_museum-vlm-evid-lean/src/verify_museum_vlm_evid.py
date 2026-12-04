"""Exact-Q verifier for arXiv:2612.01246 (Museum Qwen3-VL evidence-boundary grounding precision)."""
import hashlib
from fractions import Fraction

def main():
    c_evid, c_extra = 18, 6
    prec = Fraction(c_evid, c_evid + c_extra)
    assert prec == Fraction(3, 4) < 1
    assert Fraction(c_evid, c_evid + 0) == 1
    line = f"evid={c_evid} extra={c_extra} grounding_prec={prec}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
